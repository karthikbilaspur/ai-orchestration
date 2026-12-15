import os
from typing import Optional


def should_escalate(intent: str, amount: int, sentiment: str, policy_verdict: str, threshold: Optional[int] = None) -> tuple[bool, list[str]]:
    """Single source of truth for escalation. Returns (bool, reasons)."""
    if threshold is None:
        threshold = int(os.getenv("ESCALATION_THRESHOLD", "1000"))
    reasons: list[str] = []
    if amount > threshold:
        reasons.append(f"Refund amount {amount} > threshold {threshold}")
    if sentiment == "Angry" and intent in ["Complaint", "Refund"]:
        reasons.append("Angry customer + Complaint/Refund")
    if policy_verdict == "NEEDS INFO" and sentiment == "Angry":
        reasons.append("Needs info + angry")
    return (len(reasons) > 0, reasons)
