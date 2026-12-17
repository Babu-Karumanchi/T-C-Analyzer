import asyncio
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

import httpx

from app.config import (
    MAX_RESPONSE_BYTES,
    REQUEST_TIMEOUT,
    USER_AGENT,
)
from app.fetchers.base import Fetcher
from app.security import SecurityError, validate_public_url


class FetchError(Exception):
    pass


class FetchBlocked(FetchError):
    pass


class WebFetcher(Fetcher):
    def __init__(self):
        self.headers = {"User-Agent": USER_AGENT}

    async def _get(self, client: httpx.AsyncClient, url: str) -> httpx.Response:
        last_error = None

        for attempt in range(3):
            try:
                response = await client.get(url)

                if response.status_code in (429, 500, 502, 503, 504) and attempt < 2:
                    await asyncio.sleep(2 ** attempt)
                    continue

                return response

            except (httpx.TimeoutException, httpx.ConnectError) as exc:
                last_error = exc
                if attempt < 2:
                    await asyncio.sleep(2 ** attempt)
                    continue
                raise FetchError(f"Request failed: {exc}") from exc

        raise FetchError(f"Request failed: {last_error}")

    async def _check_robots(self, client: httpx.AsyncClient, url: str):
        robots_url = urljoin(url, "/robots.txt")

        try:
            await validate_public_url(robots_url)
        except SecurityError as exc:
            raise FetchBlocked(str(exc)) from exc

        response = await self._get(client, robots_url)

        if response.status_code == 404:
            return

        if response.status_code >= 400:
            raise FetchError(
                f"Could not verify robots.txt permissions (HTTP {response.status_code}). "
                "Paste the text or upload a file instead."
            )

        parser = RobotFileParser()
        parser.parse(response.text.splitlines())

        if not parser.can_fetch(USER_AGENT, url):
            raise FetchBlocked(
                "The website's robots.txt does not permit automated fetching. "
                "Paste the text or upload a file instead."
            )

    async def fetch(self, url: str) -> str:
        try:
            await validate_public_url(url)
        except SecurityError as exc:
            raise FetchBlocked(str(exc)) from exc

        timeout = httpx.Timeout(REQUEST_TIMEOUT)

        async with httpx.AsyncClient(
            headers=self.headers,
            timeout=timeout,
            follow_redirects=False,
        ) as client:
            await self._check_robots(client, url)

            current_url = url

            for _ in range(5):
                try:
                    await validate_public_url(current_url)
                except SecurityError as exc:
                    raise FetchBlocked(str(exc)) from exc

                response = await self._get(client, current_url)

                if response.is_redirect:
                    location = response.headers.get("location")
                    if not location:
                        raise FetchError("Redirect response had no Location header.")
                    current_url = urljoin(current_url, location)
                    continue

                if response.status_code >= 400:
                    raise FetchError(
                        f"Website returned HTTP {response.status_code}. "
                        "Paste the text or upload a file instead."
                    )

                if len(response.content) > MAX_RESPONSE_BYTES:
                    raise FetchError("Response is too large to analyze.")

                return response.text

            raise FetchError("Too many redirects.")