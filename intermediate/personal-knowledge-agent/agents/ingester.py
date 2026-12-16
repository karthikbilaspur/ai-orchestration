from typing import Any, Callable, Iterable, cast

import utils.chunker as _chunker

_chunk_text_typed = cast(Callable[..., list[dict[str, Any]]], getattr(_chunker, "chunk_text"))
chunk_text = _chunk_text_typed


class Ingester:
    """Loads docs (dict name->text) into chunks with Source labels."""
    def run(self, docs: dict[str, str]) -> list[dict[str, Any]]:
        chunks: list[dict[str, Any]] = []
        for name, text in docs.items():
            for c in chunk_text(text):
                chunks.append({"doc": name, "chunk_id": c["id"], "text": c["text"]})
        return chunks
    def load_files(self, uploaded_files: Iterable[Any]) -> dict[str, str]:
        docs: dict[str, str] = {}
        for f in uploaded_files:
            try:
                docs[f.name] = f.read().decode("utf-8", errors="ignore")
            except Exception:
                docs[f.name] = ""
        return docs
