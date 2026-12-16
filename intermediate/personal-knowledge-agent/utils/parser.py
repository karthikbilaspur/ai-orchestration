def clean_question(q: str) -> str:
    return " ".join(q.strip().split()) if q else ""
def is_followup(q: str) -> bool:
    low = q.lower().strip()
    return low.startswith(("what about", "and ", "what about his", "what about her", "and him", "and her", "tell me more"))
