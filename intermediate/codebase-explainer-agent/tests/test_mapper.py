from typing import Any

from agents.scanner import Scanner
from agents.mapper import Mapper


def test_map():
    scanned: Any = Scanner().run("data/sample_repo")
    m = Mapper().run(scanned)
    assert m["entry"] == "app.py"
    assert "auth" in str(m["imports"])
