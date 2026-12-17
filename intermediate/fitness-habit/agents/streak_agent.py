from datetime import datetime
from typing import Any

class StreakAgent:
    def run(self, logs: list[dict[str, Any]]) -> dict[str, int]:
        dates = sorted(set(l["date"] for l in logs if l.get("type") == "workout"))
        if not dates: return {"current": 0, "longest": 0, "total_workouts": 0, "consistency": 0}
        # Longest consecutive streak
        longest, cur = 1, 1
        parsed = [datetime.strptime(d, "%Y-%m-%d") for d in dates]
        for a, b in zip(parsed, parsed[1:]):
            if (b-a).days == 1: cur += 1; longest = max(longest, cur)
            elif (b-a).days > 1: cur = 1
        # Current streak: count back from last date
        current = 1
        for a, b in zip(reversed(parsed), reversed(parsed[:-1])):
            if (a-b).days == 1: current += 1
            else: break
        total_days = (parsed[-1]-parsed[0]).days + 1 if parsed else 1
        consistency = round(len(dates)/max(1,total_days)*100)
        return {"current": current, "longest": longest, "total_workouts": len([l for l in logs if l.get("type")=="workout"]), "workout_days": len(dates), "consistency": consistency}
