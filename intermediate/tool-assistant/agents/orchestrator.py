from typing import Any, Callable, Protocol, TypedDict, cast

from agents.router import Router
from agents.responder import Responder
import tools.weather as _weather_tools
import tools.search as _search_tools
import tools.notes as _notes_tools
import tools.calculator as _calculator_tools
from utils.logger import log


class ToolCall(TypedDict):
    tool: str
    args: dict[str, object]


class ToolResult(TypedDict):
    tool: str
    args: dict[str, object]
    output: object


class RouterProtocol(Protocol):
    def decide(self, message: str) -> list[ToolCall]: ...


class ResponderProtocol(Protocol):
    def run(self, user_message: str, tool_results: list[ToolResult]) -> str: ...


get_weather = cast(Callable[[str], dict[str, object]], _weather_tools.get_weather)
web_search = cast(Callable[[str], list[object]], _search_tools.web_search)
save_note = cast(Callable[[str, str], dict[str, object]], _notes_tools.save_note)
list_notes = cast(Callable[[], list[object]], _notes_tools.list_notes)
calculator = cast(Callable[[str], dict[str, object]], getattr(_calculator_tools, "calculate"))

TOOL_MAP: dict[str, Callable[..., object]] = {
    "get_weather": get_weather,
    "web_search": web_search,
    "save_note": save_note,
    "list_notes": list_notes,
    "calculator": calculator,
}


class AssistantOrchestrator:
    """Router -> Parallel Tool Executor -> Responder"""

    def __init__(self, client: object | None = None):
        self.router = cast(RouterProtocol, Router())
        self.responder = cast(ResponderProtocol, Responder(cast(Any, client)))

    def run(self, message: str) -> dict[str, object]:
        log(f"User: {message}")
        calls = self.router.decide(message)
        log(f"Router decided: tools={[c['tool'] for c in calls]}")
        results: list[ToolResult] = []
        for c in calls:
            fn = TOOL_MAP.get(c["tool"])
            if not fn:
                continue
            try:
                out = fn(**c["args"])
                results.append({"tool": c["tool"], "args": c["args"], "output": out})
                log(f"Tool {c['tool']} done")
            except Exception as e:
                results.append({"tool": c["tool"], "args": c["args"], "output": {"error": str(e)}})
        reply = self.responder.run(message, results)
        log("Responder done")
        return {"message": message, "tool_calls": calls, "tool_results": results, "reply": reply}
