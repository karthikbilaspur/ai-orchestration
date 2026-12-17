def clean_text(text: str) -> str:
    return " ".join(text.strip().splitlines()) if text else ""
def word_count(text: str) -> int:
    return len(text.split()) if text else 0
def split_into_chunks(text: str, max_chars: int = 6000) -> list[str]:
    return [text[i:i+max_chars] for i in range(0, len(text), max_chars)] if text else []
