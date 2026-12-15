from agents.rewriter import Rewriter
from agents.retriever import Retriever
from typing import Any, cast

from agents.answerer import Answerer
from utils.logger import log
from utils.parser import is_greeting
class RAGOrchestrator:
    def __init__(self, chunks: list[dict[str, Any]], client: Any = None):
        self.chunks = chunks
        self.rewriter = Rewriter(client)
        self.retriever = Retriever(cast(Any, chunks))
        self.answerer = Answerer(client)
    def run(self, question: str) -> dict[str, Any]:
        log(f"User Q: {question}")
        if is_greeting(question):
            return {"answer": "Hi! Ask me anything about your docs.", "citations": [], "queries": [], "chunks": [], "retries": 0, "needs_search": False}
        # Decide: simple heuristic - if question has >3 words, needs search
        needs_search = len(question.split()) > 2
        log(f"Orchestrator: Decide search = {'YES' if needs_search else 'NO'}")
        if not needs_search:
            return {"answer": "Ask a longer question about your docs.", "citations": [], "queries": [], "chunks": [], "retries": 0, "needs_search": False}
        rewritten: Any = getattr(self.rewriter, "run")(question)
        queries: list[str] = (
            [item for item in cast(list[object], rewritten) if isinstance(item, str)]
            if isinstance(rewritten, list)
            else [question]
        )
        log(f"Rewriter: queries={queries}")
        chunks: list[dict[str, Any]] = cast(
            list[dict[str, Any]],
            cast(Any, self.retriever).retrieve_multi(queries, top_k=3),
        )
        log(f"Retriever: top_chunks={len(chunks)}, best_score={chunks[0]['score'] if chunks else 0}")
        retries = 0
        # Retry once if weak results
        if (not chunks or chunks[0]["score"] < 0.3) and retries == 0:
            retries = 1
            log("Retriever weak - retrying with broader query")
            chunks = cast(
                list[dict[str, Any]],
                cast(Any, self.retriever).retrieve_multi(
                    [question, question + " overview"], top_k=3
                ),
            )
        result = self.answerer.run(question, chunks)
        log(f"Answerer done - citations={len(result['citations'])}")
        return {"answer": result["answer"], "citations": result["citations"], "queries": queries, "chunks": chunks, "retries": retries, "needs_search": True}
