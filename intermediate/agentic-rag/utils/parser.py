def clean_question(q: str) -> str:
    return " ".join(q.strip().split()) if q else ""
def is_greeting(q: str) -> bool:
    return q.lower().strip() in ["hi", "hello", "hey", "hi there", "hello there"]
