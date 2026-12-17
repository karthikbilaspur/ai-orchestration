def clean_text(t: str) -> str:
    return " ".join(t.strip().split()) if t else ""
