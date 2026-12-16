def clean_question(q: str) -> str:
    return " ".join(q.strip().split()) if q else ""
