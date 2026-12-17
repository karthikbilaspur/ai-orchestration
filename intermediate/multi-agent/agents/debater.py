from typing import Optional

from agents.llm_client import LLMClient
from agents.prompts import DEBATER_SYSTEM


class Debater:
    def __init__(self, client: Optional[LLMClient] = None) -> None:
        self.client: LLMClient = client or LLMClient()

    def run(self, topic: str, role: str) -> dict[str, object]:
        raw = self.client.complete(DEBATER_SYSTEM, f"Topic: {topic}\nRole: {role}")
        if self.client.demo:
            if role == "Pro":
                raw = f"PRO - FOR '{topic}'\n\nOpening: Yes - and here is why.\n1) Saves time - writers can research faster and focus on story.\n2) Lowers barrier - new writers can start without expensive tools.\n3) Better drafts - AI gives a rough draft, human gives voice.\nExample: A writer used AI for research, then wrote a scene in half the time.\nRebuttal: Con fears loss of voice - but voice comes from editing, not first draft."
            elif role == "Con":
                raw = f"CON - AGAINST '{topic}'\n\nOpening: No - it hurts more than it helps.\n1) Kills originality - everyone gets same style.\n2) Fake confidence - easy draft feels good but is shallow.\n3) Dependency - you stop thinking for yourself.\nExample: A writer who used AI for 6 months could not write without it.\nRebuttal: Pro says it saves time - but time saved is not quality gained."
            else:
                raw = f"PRACTICAL - IT DEPENDS - '{topic}'\n\nOpening: Use it for research + structure, not for voice.\n1) Use AI for: research, outline, fact-check.\n2) Don't use AI for: dialogue, character voice, final draft.\n3) Rule: AI drafts 30%, human rewrites 70%.\nExample: Research with AI, write scene yourself, edit with AI - best of both.\nRebuttal: Both sides are half right - the answer is boundaries, not ban."
        return {"role": role, "argument": raw, "words": len(raw.split())}
