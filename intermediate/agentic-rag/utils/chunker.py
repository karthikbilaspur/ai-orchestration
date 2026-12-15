def chunk_text(text: str, chunk_size: int = 400, overlap: int = 50) -> list[dict[str, int | str]]:
    """Split text into overlapping chunks. Keeps citations traceable."""
    if not text: return []
    words = text.split()
    chunks: list[dict[str, int | str]] = []
    start = 0
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunk = " ".join(words[start:end])
        chunks.append({"id": len(chunks)+1, "text": chunk})
        if end >= len(words): break
        start = end - overlap
    return chunks

def chunk_docs(docs: dict[str, str]) -> list[dict[str, int | str]]:
    all_chunks: list[dict[str, int | str]] = []
    for name, text in docs.items():
        for c in chunk_text(text):
            all_chunks.append({"doc": name, "chunk_id": c["id"], "text": c["text"]})
    return all_chunks
