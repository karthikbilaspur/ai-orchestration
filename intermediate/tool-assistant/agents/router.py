import re
class Router:
    """Keyword router (fast + testable). LLM router can replace this later."""
    def decide(self, message: str) -> list[dict[str, object]]:
        msg = message.lower()
        calls: list[dict[str, object]] = []
        # Weather - "weather in X" or "weather at X"
        m = re.search(r"weather in ([a-zA-Z\s]+)", msg)
        if "weather" in msg:
            city = m.group(1).strip().title() if m else "Bengaluru"
            # strip trailing "and save..." part
            city = re.split(r"\s+and\s+", city)[0].strip()
            calls.append({"tool": "get_weather", "args": {"city": city}})
        # Search
        if "search" in msg or "find out about" in msg or "research" in msg:
            q = re.sub(r".*(search for|search|find out about|research)\s*", "", msg).strip()
            calls.append({"tool": "web_search", "args": {"query": q or msg}})
        # Save note - "save a note: ..." / "save note ..."
        if "save" in msg and "note" in msg:
            content = re.sub(r".*save (a )?note[:\-]?\s*", "", msg, flags=re.I).strip() or message
            title = content[:40]
            calls.append({"tool": "save_note", "args": {"title": title, "content": content}})
        # List notes
        if "list" in msg and "note" in msg:
            calls.append({"tool": "list_notes", "args": {}})
        # Calculator - "what is 45 * 12" / "calculate ..."
        m2 = re.search(r"(?:what is|calculate|calc)\s+([0-9\+\-\*/\(\)\s\.\%\^]+)", msg)
        if m2:
            calls.append({"tool": "calculator", "args": {"expression": m2.group(1).strip()}})
        return calls
