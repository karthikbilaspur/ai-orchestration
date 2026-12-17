from agents.llm_client import LLMClient
from agents.prompts import IMPROVER_SYSTEM
class Improver:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()
    def run(self, question: str, answer: str) -> dict[str, str]:
        raw = self.client.complete(IMPROVER_SYSTEM, f"Q: {question}\nA: {answer}")
        if self.client.demo:
            improved = f"STAR Version (90 sec):\n\nSITUATION: {answer[:120]}...\nTASK: I needed to deliver a scene that worked on camera, not just on paper.\nACTION: I rewrote it with actions the camera can shoot, cut explanation, kept only dialogue that reveals character.\nRESULT: The scene became shorter, clearer, and the director kept it in edit.\n\nTip: Speak this in 90 seconds. Add YOUR real number / result where it says '...'."
            return {"improved": improved, "raw": raw}
        return {"improved": raw, "raw": raw}
