import asyncio

from app.analyzers.base import Analyzer
from app.config import DISCLAIMER, MAX_CONCURRENT_AI_CALLS
from app.fetchers.base import Fetcher
from app.processing.chunker import chunk_text
from app.processing.cleaner import clean_document, clean_html
from app.repository import Repository
from app.validation import is_valid_finding, normalize_for_evidence


async def run_analysis(
    repo: Repository,
    fetcher: Fetcher,
    analyzer: Analyzer,
    source_type: str,
    source_url: str | None,
    raw_text: str | None,
):
    if source_type == "url":
        if not source_url:
            raise ValueError("URL is required for URL analysis.")
        raw_html = await fetcher.fetch(source_url)
        cleaned_text = clean_html(raw_html)
    else:
        if not raw_text or not raw_text.strip():
            raise ValueError("Document text is empty.")
        cleaned_text = clean_document(raw_text)

    chunks = chunk_text(cleaned_text)
    if not chunks:
        raise ValueError("No readable text was found in the document.")

    analysis_id = await repo.create_analysis(
        source_type=source_type,
        source_url=source_url,
        disclaimer=DISCLAIMER,
    )

    try:
        semaphore = asyncio.Semaphore(MAX_CONCURRENT_AI_CALLS)

        async def analyze_one(chunk: str, index: int):
            async with semaphore:
                try:
                    return await analyzer.analyze_chunk(chunk, index)
                except Exception:
                    return []

        groups = await asyncio.gather(
            *(analyze_one(chunk, index) for index, chunk in enumerate(chunks))
        )

        all_findings = []
        for group in groups:
            all_findings.extend(group)

        valid_findings = []
        seen = set()

        for finding in all_findings:
            if not is_valid_finding(finding, cleaned_text):
                continue

            key = (
                normalize_for_evidence(finding.quote),
                finding.risk_level.value,
            )
            if key in seen:
                continue

            seen.add(key)
            valid_findings.append(
                {
                    "quote": finding.quote,
                    "risk_level": finding.risk_level.value,
                    "category": finding.category,
                    "explanation": finding.explanation,
                    "chunk_index": None,
                }
            )

        await repo.add_clauses(analysis_id, valid_findings)
        await repo.finish_analysis(analysis_id, "completed")

        return await repo.get_report(analysis_id)

    except Exception as exc:
        await repo.finish_analysis(analysis_id, "failed", str(exc))
        raise