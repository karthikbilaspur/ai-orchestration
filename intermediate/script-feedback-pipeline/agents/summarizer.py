from agents.llm_client import LLMClient
from agents.prompts import SUMMARIZER_SYSTEM

class SummarizerAgent:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()
    def run(self, script_text: str) -> dict[str, str]:
        if not script_text or len(script_text.strip()) < 20:
            raise ValueError("Script too short - paste at least 20 characters")
        raw = self.client.complete(SUMMARIZER_SYSTEM, script_text[:8000])
        return {"raw": raw, "summary": raw}
