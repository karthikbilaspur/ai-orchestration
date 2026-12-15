from typing import Any

from agents.llm_client import LLMClient

class PolicyChecker:
    def __init__(self, client: LLMClient | None = None, policy_text: str = ""):
        self.client = client or LLMClient()
        self.policy = policy_text
    def run(self, intent: str, order: dict[str, Any]) -> dict[str, str]:
        days = order.get("days_since_delivery", 0)
        has_bill = order.get("has_bill", False)
        msg = order.get("message","").lower()
        if intent == "Tracking":
            return {"verdict": "N/A", "reason": "Tracking - no policy needed, check shipment", "llm_notes": ""}
        if intent in ["Refund", "Complaint", "Exchange"]:
            if "broken" in msg or "damaged" in msg:
                if days <= 14 and has_bill: return {"verdict": "ALLOWED", "reason": "Broken product within 14 days + bill = full refund / replacement", "llm_notes": ""}
                if not has_bill: return {"verdict": "NEEDS INFO", "reason": "Broken but no bill - ask for bill / order ID", "llm_notes": ""}
            if "changed my mind" in msg or "don't like" in msg or "dont like" in msg:
                if days <= 7 and has_bill: return {"verdict": "ALLOWED", "reason": "Change of mind within 7 days + bill + unused = allowed", "llm_notes": ""}
                return {"verdict": "DENIED", "reason": f"Change of mind after 7 days ({days} days) or no bill = no refund per policy", "llm_notes": ""}
            if days <= 7 and has_bill: return {"verdict": "ALLOWED", "reason": "Within 7 days + bill = allowed", "llm_notes": ""}
            return {"verdict": "NEEDS INFO", "reason": "Check days / bill - need order details", "llm_notes": ""}
        return {"verdict": "N/A", "reason": "Product question - no policy needed", "llm_notes": ""}
