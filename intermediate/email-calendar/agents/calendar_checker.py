from typing import Any, cast

from utils.time_utils import find_clashes, find_free_slots


class CalendarChecker:
    def run(self, meetings: list[dict[str, Any]], date: str = "2026-12-08") -> dict[str, Any]:
        today = [m for m in meetings if m["date"] == date]
        clashes: list[Any] = find_clashes(cast(Any, meetings))
        free = find_free_slots(cast(Any, meetings), date)
        return {"date": date, "meetings_today": today, "clashes": clashes, "free_slots": free}
