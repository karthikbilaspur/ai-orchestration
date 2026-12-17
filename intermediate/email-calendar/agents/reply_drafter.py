from typing import Any

from agents.llm_client import LLMClient
from agents.prompts import DRAFTER_SYSTEM
class ReplyDrafter:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()
    def draft_one(self, email: dict[str, Any]) -> dict[str, Any]:
        if self.client.demo:
            if email["category"] == "Urgent":
                draft = f"Hi, noted - working on '{email['subject']}'. Will send by today 5pm. Will update if any blocker. Thanks!\n\n[DRAFT - needs your approval before sending]"
            elif email["category"] == "Reply Needed":
                draft = f"Hi, thanks for your mail on '{email['subject']}'. Yes, that works for me - let me know if you need anything else. Thanks!\n\n[DRAFT - needs your approval]"
            else:
                draft = ""
        else:
            draft = self.client.complete(DRAFTER_SYSTEM, f"Email: {email}")
        return {**email, "draft": draft}
    def draft_all(self, classified: list[dict[str, Any]]) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        for e in classified:
            if e["category"] in ["Urgent", "Reply Needed"]:
                out.append(self.draft_one(e))
        return out
