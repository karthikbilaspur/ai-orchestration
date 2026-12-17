"""Optional placeholder for a future AI coach; the app works without an API key."""
class LLMClient:
    def __init__(self, demo: bool = True):
        self.demo = demo
    def complete(self, system_prompt: str, user_prompt: str) -> str:
        return "Demo coach: keep a steady routine, use good form, and increase difficulty gradually."
