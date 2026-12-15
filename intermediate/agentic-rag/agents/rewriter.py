from agents.llm_client import LLMClient
from agents.prompts import REWRITER_SYSTEM
from typing import Optional

class Rewriter:
    def __init__(self, client: Optional[LLMClient] = None):
        self.client = client or LLMClient()
    def run(self, question: str) -> list[str]:
        raw = self.client.complete(REWRITER_SYSTEM, question)
        queries: list[str] = []
        for line in raw.splitlines():
            cleaned = line.strip().lstrip("0123456789.-) ").strip()
            if cleaned: queries.append(cleaned)
        if not queries or len(queries) < 2:
            queries = [question, f"{question} details", f"{question} background"]
        return [question] + queries[:2]  # original + 2 rewrites = 3 total
