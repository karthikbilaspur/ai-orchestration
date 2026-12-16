def clean_topic(t: str) -> str:
    return " ".join(t.strip().split()) if t else ""
