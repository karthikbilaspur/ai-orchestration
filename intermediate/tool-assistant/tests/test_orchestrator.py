from typing import cast

from agents.orchestrator import AssistantOrchestrator


def test_weather_flow():
    r = AssistantOrchestrator().run("Weather in Mumbai")
    reply = r["reply"]
    tool_calls = cast(list[object] | tuple[object, ...], r["tool_calls"])
    assert isinstance(reply, str) and "Mumbai" in reply
    assert isinstance(tool_calls, (list, tuple)) and len(tool_calls) >= 1


def test_no_tool_flow():
    r = AssistantOrchestrator().run("Hello")
    reply = r["reply"]
    assert isinstance(reply, str) and len(reply) > 10


def test_calc_flow():
    r = AssistantOrchestrator().run("What is 10 + 5?")
    reply = cast(str, r["reply"])
    assert "15" in reply
