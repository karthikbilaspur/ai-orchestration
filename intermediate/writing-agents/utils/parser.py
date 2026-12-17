def clean_topic(text: str) -> str:
    return " ".join(text.strip().split()) if text else ""

def flatten_results(search_results: dict) -> list:
    out = []
    for q, items in search_results.items():
        for it in items:
            out.append({"query": q, **it})
    return out

def count_sources(search_results: dict) -> int:
    return sum(len(v) for v in search_results.values())
