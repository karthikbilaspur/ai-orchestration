import os
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"

class LLMClient:
    """Thin wrapper so agents don't care if it's real OpenAI or demo mock."""
    def __init__(self, model: Optional[str] = None):
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        self.demo = DEMO_MODE or not self.api_key or self.api_key == "your_api_key_here"
        self.client = None
        if not self.demo:
            from openai import OpenAI
            self.client = OpenAI(api_key=self.api_key)

    def complete(self, system_prompt: str, user_prompt: str) -> str:
        if self.demo:
            return self._mock(system_prompt, user_prompt)
        if self.client is None:
            raise RuntimeError("LLM client is not initialized")
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.4,
        )
        return resp.choices[0].message.content or ""

    def _mock(self, system: str, user: str) -> str:
        # Deterministic demo responses so tests + UI work without API key
        if "summarizer" in system.lower():
            return "PREMISE: A tense confrontation.\nCHARACTERS: A, B, C\nBEATS:\n1. Setup\n2. Conflict\n3. Turn\n4. Cliffhanger\nCONFLICT: Trust vs duty"
        if "critic" in system.lower():
            return "SCORES: Structure: 7/10 | Dialogue: 6/10 | Pacing: 8/10 | Stakes: 6/10\nISSUES:\n- Dialogue feels on-the-nose in beat 2\n- Stakes unclear until beat 3\n- Pacing strong in opening"
        if "fixer" in system.lower():
            return "REWRITES:\n[Dialogue - Beat 2] Try subtext instead of stating feeling directly.\n[Stakes - Beat 3] Add one line showing what is lost if they fail."
        return "Mock response"
