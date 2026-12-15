from typing import Any, Optional

from agents.llm_client import LLMClient
from agents.prompts import ANSWERER_SYSTEM


class Answerer:
    def __init__(self, client: Optional[LLMClient] = None):
        self.client = client or LLMClient()
    def run(self, question: str, chunks: list[dict[str, Any]]) -> dict[str, Any]:
        if not chunks:
            return {"answer": "Not found in docs. Try rephrasing or adding more docs.", "citations": []}
        # Build context with Source labels
        ctx = "\n\n".join([f"[Source {i+1}] (Doc: {c['doc']}) {c['text']}" for i, c in enumerate(chunks)])
        # In DEMO mode, build extractive answer from top chunk so it always works
        if self.client.demo:
            top = chunks[0]["text"]
            answer = f"Based on your docs: {top[:500]}"
        else:
            raw = self.client.complete(ANSWERER_SYSTEM, f"Question: {question}\n\nCHUNKS:\n{ctx}")
            answer = raw
        # Add citations
        cites = [f"[Source {i+1}] {c['doc']} - chunk {c['chunk_id']}" for i, c in enumerate(chunks)]
        answer = answer + "\n\n**Sources:**\n" + "\n".join(cites)
        return {"answer": answer, "citations": cites, "chunks_used": len(chunks)}
