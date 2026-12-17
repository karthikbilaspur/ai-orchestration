from agents.llm_client import LLMClient
from agents.prompts import INSTAGRAM_SYSTEM
class InstagramAgent:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()
    def run(self, text: str) -> dict[str, str]:
        raw = self.client.complete(INSTAGRAM_SYSTEM, text[:6000])
        return {"raw": raw, "caption": raw}
