from datetime import date, timedelta
from typing import Any

class Checker:
    def run(self, logs: list[dict[str, Any]], plan: dict[str, Any], start: date | None = None, end: date | None = None) -> dict[str, Any]:
        planned = plan.get("weekly_plan", [])
        workouts = [x for x in logs if x.get("type") == "workout"]
        matched: list[dict[str, Any]] = []
        missed: list[dict[str, Any]] = []
        if start and end:
            dates = [start + timedelta(days=i) for i in range((end-start).days+1)]
        else:
            dates = []
        for item in planned:
            day_name = str(item.get("day", "")).lower()[:3]
            exercise = item.get("exercise")
            candidates = [x for x in workouts if x.get("exercise") == exercise]
            if dates:
                candidates = [x for x in candidates if date.fromisoformat(x["date"]) in dates
                              and date.fromisoformat(x["date"]).strftime("%a").lower()[:3] == day_name]
            if candidates:
                matched.append(item)
            else:
                missed.append(item)
        return {
            "planned": len(planned), "completed": len(matched), "missed": missed,
            "missed_exercises": sorted({x.get("exercise", "") for x in missed}),
            "message": f"{len(matched)} of {len(planned)} planned exercise types/sessions matched."
        }
