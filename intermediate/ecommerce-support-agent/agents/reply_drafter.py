from typing import Any, Optional

from agents.llm_client import LLMClient
from agents.prompts import DRAFTER_SYSTEM


class ReplyDrafter:
    def __init__(self, client: Optional[LLMClient] = None) -> None:
        self.client: LLMClient = client or LLMClient()

    def run(self, intent: str, policy: dict[str, Any], sentiment: str, order: dict[str, Any]) -> dict[str, str]:
        del sentiment
        customer = order.get("customer", "Customer")
        if self.client.demo:
            if policy["verdict"] == "ALLOWED":
                draft = f"Hi {customer}, sorry for the trouble. Your request is covered by our policy ({policy['reason']}). We will process refund / replacement and update you in 24 hrs. Thanks for your patience." 
            elif policy["verdict"] == "DENIED":
                draft = f"Hi {customer}, I understand. As per policy: {policy['reason']}. As an alternative, we can offer store credit / exchange if eligible. Let me know if that helps." 
            elif policy["verdict"] == "NEEDS INFO":
                draft = f"Hi {customer}, to help you faster, please share your Order ID / bill photo. Once we have it, we will check and update you." 
            else:
                draft = f"Hi {customer}, thanks for reaching out. Your order is in transit - delivery in 3-5 days. You can track it from your orders page. Let me know if you need anything else." 
        else:
            draft = self.client.complete(DRAFTER_SYSTEM, f"Intent: {intent} Policy: {policy} Order: {order}")
        return {"draft": draft + "\n\n[DRAFT - agent must approve before sending]"}
