from agents.llm_client import LLMClient
from agents.prompts import CLASSIFIER_SYSTEM


class Classifier:
    def __init__(self, client: LLMClient | None = None) -> None:
        self.client = client or LLMClient()

    def classify_one(self, email: dict[str, object]) -> dict[str, object]:
        text = (str(email.get("subject", "")) + " " + str(email.get("body", ""))).lower()
        # Rule-based - reliable in DEMO, LLM refines in real mode
        if any(w in text for w in ["lottery", "you won", "click now", "claim prize"]):
            cat, reason = "Spam", "Lottery / prize / click link - classic spam"
        elif any(w in text for w in ["urgent", "by today", "deadline", "client is waiting", "asap"]):
            cat, reason = "Urgent", "Deadline today / waiting"
        elif any(w in text for w in ["can we", "please reply", "let me know", "are you free", "reschedule", "reply"]):
            cat, reason = "Reply Needed", "Asking for reply / decision"
        else:
            cat, reason = "FYI", "No action needed"
        llm = self.client.complete(CLASSIFIER_SYSTEM, text)
        return {**email, "category": cat, "reason": reason, "llm_notes": llm}

    def classify_all(self, emails: list[dict[str, object]]) -> list[dict[str, object]]:
        return [self.classify_one(e) for e in emails]
