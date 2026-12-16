import re, math
from collections import Counter
from typing import Any
class VectorStore:
    """TF-IDF store - swap with ChromaDB later, same add()/search() API."""
    def __init__(self):
        self.docs: list[dict[str, Any]] = []
    def _tokens(self, text: str) -> list[str]:
        return re.findall(r"\w+", text.lower())
    def add(self, doc_id: str, text: str, meta: dict[str, Any] | None = None) -> None:
        self.docs.append({"id": doc_id, "text": text, "meta": meta or {}, "tf": Counter(self._tokens(text))})
    def _idf(self, term: str) -> float:
        n = len(self.docs) or 1
        df = sum(1 for d in self.docs if term in d["tf"])
        return math.log((1+n)/(1+df)) + 1
    def search(self, query: str, top_k: int = 3) -> list[dict[str, Any]]:
        q = self._tokens(query)
        stop = {"what","who","when","where","why","how","is","the","a","an","in","of","to","about"}
        q = [w for w in q if w not in stop and len(w) > 2]
        scored: list[dict[str, Any]] = []
        for d in self.docs:
            score = sum(d["tf"][t] * self._idf(t) for t in set(q) if t in d["tf"])
            # Normalise by query length so score is 0-1-ish
            norm = score / max(1, len(set(q)))
            if norm > 0:
                scored.append({**d, "score": round(norm, 2)})
        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]
