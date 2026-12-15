from typing import Optional

from agents.llm_client import LLMClient
from agents.prompts import INTENT_SYSTEM


class IntentAgent:
    def __init__(self, client: Optional[LLMClient] = None) -> None:
        self.client: LLMClient = client or LLMClient()

    def run(self, message: str) -> dict[str, object]:
        low = message.lower()
        if any(w in low for w in ["refund", "return my money", "money back"]): intent="Refund"
        elif any(w in low for w in ["where is", "tracking", "track", "not delivered", "delay"]): intent="Tracking"
        elif any(w in low for w in ["broken", "damaged", "worst", "cheated", "angry", "complaint"]): intent="Complaint"
        elif any(w in low for w in ["exchange", "replace", "different size", "swap"]): intent="Exchange"
        elif any(w in low for w in ["size", "cotton", "material", "how", "what is", "tell me"]): intent="Product Question"
        else: intent="Product Question"
        llm = self.client.complete(INTENT_SYSTEM, message)
        return {"intent": intent, "llm_notes": llm}
