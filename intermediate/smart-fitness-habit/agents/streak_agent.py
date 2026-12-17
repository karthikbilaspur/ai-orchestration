from datetime import date, timedelta

class StreakAgent:
    def run(self, logs: list[dict[str, str]], today: date | None = None) -> dict[str, int]:
        today = today or date.today()
        days = sorted({date.fromisoformat(x["date"]) for x in logs if x.get("type") == "workout"})
        if not days:
            return {"current": 0, "longest": 0, "workout_days": 0, "total_workouts": 0, "consistency": 0}
        longest = run = 1
        for prev, cur in zip(days, days[1:]):
            run = run + 1 if (cur - prev).days == 1 else 1
            longest = max(longest, run)
        latest = days[-1]
        current = 0
        # A streak remains current if the latest workout was today or yesterday.
        if latest >= today - timedelta(days=1):
            cursor = latest
            current = 1
            for prev in reversed(days[:-1]):
                if (cursor - prev).days == 1:
                    current += 1
                    cursor = prev
                else:
                    break
        span = (days[-1] - days[0]).days + 1
        return {
            "current": current, "longest": longest, "workout_days": len(days),
            "total_workouts": sum(1 for x in logs if x.get("type") == "workout"),
            "consistency": round(len(days) / span * 100) if span else 0
        }
