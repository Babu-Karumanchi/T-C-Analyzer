import re

from bs4 import BeautifulSoup


def clean_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(
        ["script", "style", "noscript", "nav", "footer", "header", "aside", "form"]
    ):
        tag.decompose()

    text = soup.get_text(separator="\n")
    return clean_text(text)


def clean_text(text: str) -> str:
    lines = []

    for line in text.splitlines():
        line = re.sub(r"\s+", " ", line).strip()
        if line:
            lines.append(line)

    return "\n".join(lines)


def clean_document(raw: str) -> str:
    if re.search(r"<(html|body|div|p|section)\b", raw, re.IGNORECASE):
        return clean_html(raw)
    return clean_text(raw)