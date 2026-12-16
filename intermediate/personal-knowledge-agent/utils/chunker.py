def chunk_text(text: str, chunk_size: int = 300, overlap: int = 30) -> list[dict[str, int | str]]:
    if not text: return []
    words = text.split()
    chunks: list[dict[str, int | str]] = []
    start = 0
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append({"id": len(chunks)+1, "text": " ".join(words[start:end])})
        if end >= len(words): break
        start = end - overlap
    return chunks
