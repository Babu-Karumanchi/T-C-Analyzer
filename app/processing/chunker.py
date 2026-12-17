def chunk_text(text: str, max_chars: int = 12000, overlap: int = 200) -> list[str]:
    text = text.strip()
    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):
        end = min(len(text), start + max_chars)

        if end < len(text):
            cut = text.rfind("\n", start, end)
            if cut == -1 or cut < start + max_chars // 2:
                cut = text.rfind(" ", start, end)
            if cut != -1 and cut > start:
                end = cut

        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        next_start = end - overlap
        if next_start <= start:
            next_start = end

        start = next_start

    return chunks