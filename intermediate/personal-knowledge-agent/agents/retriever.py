from typing import Any, cast

from utils.vector_store import VectorStore


class Retriever:
    def __init__(self, chunks: list[dict[str, Any]]):
        self.chunks = chunks
        self.store = VectorStore()
        for c in chunks:
            self.store.add(  # pyright: ignore[reportUnknownMemberType]
                f"{c['doc']}#{c['chunk_id']}", str(c["text"]), meta=c
            )
    def retrieve(self, query: str, top_k: int = 3) -> list[dict[str, Any]]:
        hits = self.store.search(query, top_k=top_k)  # pyright: ignore[reportUnknownMemberType]
        out: list[dict[str, Any]] = []
        for h in hits:
            meta = cast(dict[str, Any], h["meta"])
            out.append({**meta, "score": h["score"]})
        return out
