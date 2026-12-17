from typing import Any, cast

from agents.llm_client import LLMClient

class Responder:
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()
    def run(self, user_message: str, tool_results: list[dict[str, Any]]) -> str:
        _ = user_message
        if not tool_results:
            return "I can help with: weather, web search, saving/listing notes, and calculations. Try: 'Weather in Mumbai' or 'Save a note: my idea'"
        # Deterministic formatting - no LLM needed for simple tool outputs, keeps it reliable
        parts: list[str] = []
        for tr in tool_results:
            tool, out = tr.get("tool"), tr.get("output")
            if tool == "get_weather":
                if isinstance(out, dict):
                    weather = cast(dict[str, Any], out)
                    parts.append(f"🌤️ Weather in {weather.get('city')}: {weather.get('temp_c')}°C, {weather.get('condition')}, Humidity {weather.get('humidity')}%")
                else:
                    parts.append(str(out))
            elif tool == "web_search":
                if isinstance(out, list):
                    results = cast(list[dict[str, Any]], out)
                    lines = "\n".join([f"- {r['title']}: {r['snippet']}" for r in results])
                    parts.append(f"🔍 Search results:\n{lines}")
                else:
                    parts.append(str(out))
            elif tool == "save_note":
                if isinstance(out, dict):
                    saved = cast(dict[str, Any], out)
                    note = saved.get("note")
                    note_dict = cast(dict[str, Any], note) if isinstance(note, dict) else None
                    title = note_dict.get("title") if note_dict is not None else None
                    parts.append(f"✅ Note saved! (Total notes: {saved.get('total')}) - {title}")
                else:
                    parts.append(str(out))
            elif tool == "list_notes":
                if not out:
                    parts.append("📝 No notes yet.")
                elif isinstance(out, list):
                    notes = cast(list[dict[str, Any]], out)
                    parts.append("📝 Your notes:\n" + "\n".join([
                        f"{n['id']}. {n['title']} - {str(n['content'])[:80]}"
                        for n in notes
                    ]))
                else:
                    parts.append(str(out))
            elif tool == "calculator":
                if isinstance(out, dict):
                    calculation = cast(dict[str, Any], out)
                    if "error" in calculation:
                        parts.append(f"❌ Calc error: {calculation['error']}")
                    else:
                        parts.append(f"🧮 {calculation['expression']} = {calculation['result']}")
                else:
                    parts.append(str(out))
            else:
                parts.append(str(out))
        return "\n\n".join(parts)
