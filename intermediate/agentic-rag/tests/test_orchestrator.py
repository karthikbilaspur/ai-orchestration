from typing import Any, Callable, Protocol, TypedDict, cast

from agents.orchestrator import RAGOrchestrator
from utils.chunker import chunk_docs as _chunk_docs


class RAGResult(TypedDict):
    answer: str
    citations: list[str]
    needs_search: bool


class RAGOrchestratorProtocol(Protocol):
    def run(self, question: str) -> RAGResult: ...

chunk_docs = cast(Callable[[dict[str, str]], list[dict[str, Any]]], _chunk_docs)

DOCS: dict[str, str] = {"a.txt": "Kanhoji Angre was commander of Maratha navy. He defended Konkan coast against British."}


def test_full_rag():
    chunks = chunk_docs(DOCS)
    r = cast(RAGResult, RAGOrchestrator(chunks).run("Who led the Maratha navy?"))
    assert "Kanhoji" in r["answer"] or "Not found" not in r["answer"]
    assert len(r["citations"])>=1
def test_greeting_no_search():
    chunks = chunk_docs(DOCS)
    r = cast(RAGOrchestratorProtocol, RAGOrchestrator(chunks)).run("hi")
    assert r["needs_search"] is False
