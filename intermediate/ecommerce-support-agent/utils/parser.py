import re
def extract_amount(text: str) -> int:
    m = re.search(r"(\d{2,6})", text)
    return int(m.group(1)) if m else 0
def clean_text(t: str) -> str:
    return " ".join(t.strip().split()) if t else ""
