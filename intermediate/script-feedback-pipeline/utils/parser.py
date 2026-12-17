def clean_script(text: str) -> str:
    """Strip extra blank lines, keep INT./EXT. lines intact."""
    if not text:
        return ""
    lines = [l.rstrip() for l in text.splitlines()]
    # collapse 3+ blank lines to 2
    out: list[str] = []
    blank = 0
    for l in lines:
        if l.strip() == "":
            blank += 1
            if blank > 2:
                continue
        else:
            blank = 0
        out.append(l)
    return "\n".join(out).strip()

def word_count(text: str) -> int:
    return len(text.split()) if text else 0

def estimate_read_time(text: str) -> float:
    # ~130 wpm for script reading
    return round(word_count(text) / 130, 1) if text else 0.0
