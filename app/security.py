import asyncio
import ipaddress
import socket
from urllib.parse import urlparse


class SecurityError(Exception):
    pass


def _is_blocked_ip(ip_text: str) -> bool:
    ip = ipaddress.ip_address(ip_text)
    return (
        ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_multicast
        or ip.is_reserved
        or ip.is_unspecified
    )


async def validate_public_url(url: str) -> str:
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        raise SecurityError("Only http and https URLs are allowed.")

    if not parsed.hostname:
        raise SecurityError("URL must contain a hostname.")

    hostname = parsed.hostname.lower()

    if hostname in {"localhost", "127.0.0.1", "::1"}:
        raise SecurityError("Localhost URLs are not allowed.")

    try:
        infos = await asyncio.to_thread(socket.getaddrinfo, hostname, None)
    except socket.gaierror as exc:
        raise SecurityError(f"Could not resolve hostname: {hostname}") from exc

    for info in infos:
        ip_text = info[4][0]
        if _is_blocked_ip(ip_text):
            raise SecurityError(
                f"URL resolves to a private or internal address: {ip_text}"
            )

    return url