from agents.llm_client import LLMClient
from agents.prompts import FIXER_SYSTEM

class FixerAgent:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()
    def run(self, script_text: str, critic_output: str) -> dict[str, str]:
        prompt = f"CRITIC FEEDBACK:\n{critic_output}\n\nSCRIPT:\n{script_text[:8000]}"
        raw = self.client.complete(FIXER_SYSTEM, prompt)
        return {"raw": raw, "rewrites": raw}
