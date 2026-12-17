from collections.abc import Callable
from typing import cast

from tools.weather import get_weather as _get_weather
from tools.search import web_search as _web_search
from tools.calculator import calculator

get_weather = cast(Callable[[str], dict[str, object]], _get_weather)
web_search = cast(Callable[[str], list[dict[str, str]]], _web_search)


def test_weather():
    out = get_weather("Mumbai")
    assert out["city"] == "Mumbai" and "temp_c" in out


def test_search():
    out: list[dict[str, str]] = web_search("Maratha navy")
    assert len(out)==2 and "title" in out[0]


def test_calc():
    assert calculator("45 * 12 + 30")["result"]==570


def test_calc_error():
    assert "error" in calculator("10 / 0") or "error" in calculator("hello")
