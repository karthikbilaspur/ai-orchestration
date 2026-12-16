from typing import Any, cast

from agents.answerer import Answerer
from agents.chat_memory import ChatMemory
from agents.ingester import Ingester
from agents.retriever import Retriever
from utils.logger import log


Chunk = dict[str, Any]


class KnowledgeOrchestrator:
    def __init__(self, docs: dict[str, str], client: Any | None = None):
        self.ingester = Ingester()
        self.chunks = self.ingester.run(docs)
        self.retriever = Retriever(self.chunks)
        self.answerer = Answerer(client)
        self.memory = ChatMemory()
        log(f"Docs loaded - files={len(docs)} chunks={len(self.chunks)}")

    def run(self, question: str) -> dict[str, Any]:
        log(f"User Q: {question}")
        resolved = self.memory.resolve(question)
        retriever: Any = self.retriever
        chunks = cast(
            list[Any],
            retriever.retrieve(resolved, top_k=3),
        )
        best: Any = chunks[0]["score"] if chunks else 0
        log(f"Retriever: top_chunks={len(chunks)} best_score={best}")
        result = self.answerer.run(resolved, chunks)
        self.memory.add(question, result["answer"])
        log(f"Answerer: found={result['found']}")
        return {
            "question": question,
            "resolved": resolved,
            "answer": result["answer"],
            "citations": result["citations"],
            "found": result["found"],
            "chunks": chunks,
            "history": self.memory.get_history(),
        }
