import re

from app.schemas import Finding


def normalize_for_evidence(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def is_valid_finding(finding: Finding, source_text: str) -> bool:
    quote = normalize_for_evidence(finding.quote)
    source = normalize_for_evidence(source_text)

    if len(quote) < 10:
        return False

    return quote in source