import os
from dotenv import load_dotenv
load_dotenv()
DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"
class LLMClient:
    def __init__(self, model: str | None = None):
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        self.demo = DEMO_MODE or not self.api_key or self.api_key == "your_api_key_here"
        self.client = None
        if not self.demo:
            from openai import OpenAI
            self.client = OpenAI(api_key=self.api_key)
    def complete(self, system_prompt: str, user_prompt: str) -> str:
        if self.demo:
            return "MOCK_RESPONSE"
        if self.client is None:
            raise RuntimeError("OpenAI client is not initialized")
        resp = self.client.chat.completions.create(model=self.model, messages=[{"role":"system","content":system_prompt},{"role":"user","content":user_prompt}], temperature=0.3)
        content = resp.choices[0].message.content
        if content is None:
            raise RuntimeError("OpenAI returned no content")
        return content
