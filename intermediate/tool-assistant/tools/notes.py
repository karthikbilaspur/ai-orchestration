import json, pathlib, datetime
from typing import TypedDict, cast

class Note(TypedDict):
    id: int
    title: str
    content: str
    created_at: str

NOTES_FILE = pathlib.Path(__file__).parent.parent / "notes.json"
def _load() -> list[Note]:
    if not NOTES_FILE.exists(): return []
    try: return cast(list[Note], json.loads(NOTES_FILE.read_text(encoding="utf-8")))
    except Exception: return []
def _save(notes: list[Note]):
    NOTES_FILE.write_text(json.dumps(notes, indent=2), encoding="utf-8")
def save_note(title: str, content: str) -> dict[str, object]:
    notes = _load()
    note: Note = {"id": len(notes)+1, "title": title or "Untitled", "content": content, "created_at": datetime.datetime.now().isoformat(timespec="seconds")}
    notes.append(note); _save(notes)
    return {"saved": True, "note": note, "total": len(notes)}
def list_notes() -> list[Note]:
    return _load()
def clear_notes() -> dict[str, bool]:
    _save([]); return {"cleared": True}
