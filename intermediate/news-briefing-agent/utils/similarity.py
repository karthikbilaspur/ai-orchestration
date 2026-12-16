import re
def _words(text: str) -> set[str]:
    return set(re.findall(r"\w+", text.lower()))
def jaccard(a: str, b: str) -> float:
    wa, wb = _words(a), _words(b)
    if not wa or not wb: return 0.0
    return len(wa & wb) / len(wa | wb)
def is_duplicate(a: dict[str, str], b: dict[str, str]) -> bool:
    if a.get("url") and a.get("url") == b.get("url"): return True
    if a.get("title","").lower().strip() == b.get("title","").lower().strip(): return True
    return jaccard(a.get("text",""), b.get("text","")) > 0.8
