from typing import Optional

from agents.llm_client import LLMClient
from agents.prompts import PLANNER_SYSTEM

class PlannerAgent:
    def __init__(self, client: Optional[LLMClient] = None):
        self.client = client or LLMClient()

    def run(self, topic: str) -> list[str]:
        if not topic or len(topic.strip()) < 3:
            raise ValueError("Topic too short - enter at least 3 characters")
        raw = self.client.complete(PLANNER_SYSTEM, f"Topic: {topic}")
        queries = self.parse_queries(raw, topic)
        return queries

    @staticmethod
    def parse_queries(raw: str, topic: str) -> list[str]:
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
        queries: list[str] = []
        for line in lines:
            # strip "1. " / "- " prefixes
            cleaned = line.lstrip("0123456789.-) ").strip()
            if cleaned:
                queries.append(f"{topic} - {cleaned}")
        # Fallback if LLM returns weird format
        if len(queries) < 4:
            queries = [
                f"{topic} - history and origins",
                f"{topic} - key people and leaders",
                f"{topic} - major conflicts and turning points",
                f"{topic} - daily life and visual details",
            ]
        return queries[:4]
