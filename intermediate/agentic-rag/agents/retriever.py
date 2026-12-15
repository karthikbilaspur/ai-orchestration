import re
from typing import TypedDict


class Chunk(TypedDict):
    text: str
    doc: str
    chunk_id: str | int


class ScoredChunk(Chunk):
    score: float


class Retriever:
    """Keyword retriever + re-ranker. Swap with ChromaDB in real version."""
    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
    def score(self, query: str, chunk_text: str) -> float:
        q_words = set(re.findall(r"\w+", query.lower()))
        c_words = set(re.findall(r"\w+", chunk_text.lower()))
        if not q_words: return 0.0
        # Stopwords removal for better scoring
        stop = {"who","what","when","where","why","how","is","the","a","an","in","of","to","did","does","was"}
        q_words = {w for w in q_words if w not in stop and len(w) > 2}
        if not q_words: return 0.0
        return len(q_words & c_words) / len(q_words)
    def retrieve(self, query: str, top_k: int = 3) -> list[ScoredChunk]:
        scored: list[ScoredChunk] = []
        for c in self.chunks:
            s = self.score(query, c["text"])
            if s > 0:
                scored.append({**c, "score": round(s, 2)})
        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]
    def retrieve_multi(self, queries: list[str], top_k: int = 3) -> list[ScoredChunk]:
        # Fusion: best score across all rewritten queries
        best: dict[tuple[str, str | int], ScoredChunk] = {}
        for q in queries:
            for r in self.retrieve(q, top_k=5):
                key = (r["doc"], r["chunk_id"])
                if key not in best or r["score"] > best[key]["score"]:
                    best[key] = r
        out = sorted(best.values(), key=lambda x: x["score"], reverse=True)
        return out[:top_k]
