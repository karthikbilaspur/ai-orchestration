from typing import Any, cast

from agents.router import Router


def test_weather_route():
    calls = cast(list[dict[str, Any]], Router().decide("Weather in Mumbai"))
    assert any(c["tool"] == "get_weather" and c["args"]["city"] == "Mumbai" for c in calls)


def test_search_route():
    calls = Router().decide("Search for Maratha navy")
    assert any(c["tool"]=="web_search" for c in calls)
def test_save_note_route():
    calls = Router().decide("Save a note: cyber wrestling arena idea")
    assert any(c["tool"]=="save_note" for c in calls)
def test_multi_tool_route():
    calls = Router().decide("Weather in Bengaluru and save it as note")
    tools = [c["tool"] for c in calls]
    assert "get_weather" in tools and "save_note" in tools
def test_calc_route():
    calls = Router().decide("What is 45 * 12 + 30?")
    assert any(c["tool"]=="calculator" for c in calls)
