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
            return self._mock(system_prompt, user_prompt)
        assert self.client is not None
        resp = self.client.chat.completions.create(model=self.model, messages=[{"role":"system","content":system_prompt},{"role":"user","content":user_prompt}], temperature=0.6)
        return resp.choices[0].message.content or ""
    def _mock(self, system: str, user: str) -> str:
        if "tweet" in system.lower():
            return "1/ Hook: This changes everything...\n2/ Point one...\n3/ Point two...\n4/ Example...\n5/ Takeaway...\n6/ Follow for more"
        if "youtube" in system.lower():
            return "TITLE: The Truth Nobody Tells You\nHOOK: In 30 seconds...\nOUTLINE:\n1. Setup\n2. Problem\n3. Solution\n4. Proof\nCTA: Subscribe + comment"
        if "instagram" in system.lower():
            return "CAPTION: This one hit me hard... Read this if you are stuck.\n\nSave this for later.\n\n#writing #creator #storytelling #content #growth"
        return "Mock response"
