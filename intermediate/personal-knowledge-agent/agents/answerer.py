from typing import TypedDict

from agents.llm_client import LLMClient
from agents.prompts import ANSWERER_SYSTEM

THRESHOLD = 0.15


class Chunk(TypedDict):
    doc: str
    text: str
    chunk_id: int | str
    score: float


class Answer(TypedDict):
    answer: str
    citations: list[str]
    found: bool


class Answerer:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()

    def run(self, question: str, chunks: list[Chunk]) -> Answer:
        if not chunks or chunks[0].get("score", 0) < THRESHOLD:
            return {"answer": "Not in your docs. I don't have this in your notes / scripts. Add a doc about it and ask again.", "citations": [], "found": False}
        ctx = "\n\n".join([f"[Source {i+1}] ({c['doc']}) {c['text']}" for i, c in enumerate(chunks)])
        if self.client.demo:
            # Extractive demo answer - always grounded
            answer = f"From your docs: {chunks[0]['text'][:450]}"
        else:
            answer = self.client.complete(ANSWERER_SYSTEM, f"Question: {question}\n\nCHUNKS:\n{ctx}")
        cites = [f"[Source {i+1}] {c['doc']} - chunk {c['chunk_id']} (score {c['score']})" for i, c in enumerate(chunks)]
        answer = answer + "\n\n**Sources:**\n" + "\n".join(cites)
        return {"answer": answer, "citations": cites, "found": True}
