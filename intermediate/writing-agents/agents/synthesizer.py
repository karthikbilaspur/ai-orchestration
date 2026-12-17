from agents.llm_client import LLMClient
from agents.prompts import SYNTHESIZER_SYSTEM

class SynthesizerAgent:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()

    def run(self, topic: str, search_results: dict[str, list[dict[str, object]]]) -> dict[str, str]:
        # Flatten results into readable context
        parts: list[str] = []
        for q, items in search_results.items():
            parts.append(f"\nQUERY: {q}")
            for it in items:
                parts.append(f"- {it.get('title','')}: {it.get('snippet','')}")
        context = "\n".join(parts)[:8000]
        raw = self.client.complete(SYNTHESIZER_SYSTEM, f"Topic: {topic}\n\nSEARCH RESULTS:\n{context}")
        return {"raw": raw, "brief": raw}
