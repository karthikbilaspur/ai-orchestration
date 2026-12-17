from typing import Any, cast

from utils.time_utils import find_free_slots


class Rescheduler:
    def suggest(self, clash: dict[str, Any], meetings: list[dict[str, Any]]) -> dict[str, Any]:
        date = clash["a"]["date"]
        free = find_free_slots(cast(Any, meetings), date)
        # Suggest moving the SECOND meeting (b) to first free slot after clash
        suggestion = ""
        if free:
            slot = free[0]
            suggestion = f"Move '{clash['b']['title']}' to {slot['start']}-{slot['end']} on {date} (free slot). Or: {free[1]['start']}-{free[1]['end']} if you prefer later." if len(free)>1 else f"Move '{clash['b']['title']}' to {slot['start']}-{slot['end']} on {date}."
        return {"clash": clash, "suggestion": suggestion, "free_slots": free}
    def suggest_all(self, clashes: list[dict[str, Any]], meetings: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [self.suggest(c, meetings) for c in clashes]
