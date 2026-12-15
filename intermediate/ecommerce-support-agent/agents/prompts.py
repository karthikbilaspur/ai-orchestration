INTENT_SYSTEM = """Classify: Refund / Tracking / Complaint / Product Question / Exchange. Output one word + reason."""
POLICY_SYSTEM = """You check policy doc. Output: ALLOWED / DENIED / NEEDS INFO + which policy line applies. Never invent policy."""
SENTIMENT_SYSTEM = """Classify: Angry / Neutral / Happy. Angry = caps, swear, 'very angry', 'worst', 'cheated'."""
DRAFTER_SYSTEM = """Draft polite support reply. Use policy verdict. If DENIED, offer alternative. If ESCALATE, say 'forwarding to manager'. Never promise refund you can't approve."""
