def web_search(query: str) -> list[dict[str, str]]:
    q = (query or "").strip()
    return [
        {"title": f"{q} - Result 1", "snippet": f"Overview of {q}. Useful summary.", "url": "https://example.com/1"},
        {"title": f"{q} - Result 2", "snippet": f"Detail about {q}.", "url": "https://example.com/2"},
    ]
