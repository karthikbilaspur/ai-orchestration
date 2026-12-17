from datetime import date
from typing import Any

VALID_TYPES = {"workout", "food", "water", "sleep", "habit"}

class LoggerAgent:
    def __init__(self, logs: list[dict[str, Any]] | None = None):
        self.logs = list(logs or [])

    def add(self, entry: dict[str, Any]) -> dict[str, Any]:
        item = dict(entry)
        if item.get("type") not in VALID_TYPES:
            raise ValueError(f"Entry type must be one of: {', '.join(sorted(VALID_TYPES))}")
        try:
            date.fromisoformat(str(item["date"]))
        except (KeyError, ValueError, TypeError):
            raise ValueError("Date must use YYYY-MM-DD format.")
        if not str(item.get("exercise", "")).strip():
            raise ValueError("Entry name cannot be empty.")
        try:
            value = float(item.get("value", 0))
        except (TypeError, ValueError):
            raise ValueError("Value must be numeric.")
        if value < 0:
            raise ValueError("Value cannot be negative.")
        item["value"] = value
        item.setdefault("unit", "")
        item.setdefault("notes", "")
        self.logs.append(item)
        return item

    def get_by_type(self, kind: str) -> list[dict[str, Any]]:
        return [x for x in self.logs if x.get("type") == kind]

    def get_workouts(self): return self.get_by_type("workout")
    def get_food(self): return self.get_by_type("food")
    def total_value(self, kind: str, day: str | None = None) -> float:
        entries = self.get_by_type(kind)
        if day:
            entries = [x for x in entries if x.get("date") == day]
        return sum(float(x.get("value", 0)) for x in entries)
