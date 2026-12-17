from collections.abc import Callable
from pathlib import Path
from typing import Any, cast

import pytest
import tools.notes as notes

save_note: Callable[[str, str], dict[str, Any]] = cast(
    Callable[[str, str], dict[str, Any]], notes.save_note
)
list_notes: Callable[[], list[dict[str, Any]]] = cast(
    Callable[[], list[dict[str, Any]]], notes.list_notes
)
clear_notes: Callable[[], dict[str, Any]] = cast(
    Callable[[], dict[str, Any]], notes.clear_notes
)


def test_save_and_list(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import tools.notes as n
    monkeypatch.setattr(n, "NOTES_FILE", tmp_path / "notes.json")
    clear_notes()
    out = save_note("Test", "hello world")
    assert out["saved"] is True
    notes = list_notes()
    assert len(notes)==1 and notes[0]["content"]=="hello world"
