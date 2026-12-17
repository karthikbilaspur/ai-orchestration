import re
from typing import Optional
from agents.llm_client import LLMClient
from agents.prompts import CRITIC_SYSTEM

class CriticAgent:
    def __init__(self, client: Optional[LLMClient] = None):
        self.client = client or LLMClient()
    def run(self, script_text: str, summary: str, focus: str = "All") -> dict[str, object]:
        prompt = f"FOCUS: {focus}\n\nSUMMARY:\n{summary}\n\nSCRIPT:\n{script_text[:8000]}"
        raw = self.client.complete(CRITIC_SYSTEM, prompt)
        scores = self.parse_scores(raw)
        return {"raw": raw, "scores": scores, "focus": focus}
    @staticmethod
    def parse_scores(text: str) -> dict[str, int]:
        # Looks for "Structure: 7/10" style patterns, defaults to 5 if missing
        out: dict[str, int] = {}
        for key in ["structure", "dialogue", "pacing", "stakes"]:
            m = re.search(rf"{key}\s*:\s*(\d+)", text, re.I)
            out[key] = int(m.group(1)) if m else 5
        return out
