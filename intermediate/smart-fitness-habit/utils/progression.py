from datetime import date

LADDER = {
    "High Plank": ["High Plank", "Shoulder-tap Plank", "Plank with Leg Lift"],
    "Wall Pushup": ["Wall Pushup", "Knee Pushup", "Full Pushup"],
    "Squat": ["Bodyweight Squat", "Jump Squat", "Bulgarian Split Squat"],
}
TARGETS = {"High Plank": 90, "Wall Pushup": 15, "Squat": 20}

def next_variation(exercise: str, logs: list[dict[str, object]]) -> dict[str, object]:
    ladder = LADDER.get(exercise)
    if not ladder:
        return {"exercise": exercise, "next": exercise, "upgrade": False, "reason": "No progression ladder configured."}
    target = TARGETS.get(exercise, 999)
    hits_by_day: dict[date, bool] = {}
    for item in logs:
        if item.get("type") == "workout" and item.get("exercise") == exercise:
            raw_value = item.get("value", 0)
            raw_date = item.get("date")
            if not isinstance(raw_value, (str, int, float)) or not isinstance(raw_date, str):
                continue
            try:
                value = float(raw_value)
                day = date.fromisoformat(raw_date)
            except (ValueError, TypeError):
                continue
            if value >= target:
                hits_by_day[day] = True
    qualifying = sorted(hits_by_day)
    consecutive = any((b-a).days == 1 for a, b in zip(qualifying, qualifying[1:]))
    if consecutive:
        # Find the current variation index from explicit variation logs if present.
        explicit_variations = [
            ladder.index(exercise_name)
            for item in logs
            if isinstance((exercise_name := item.get("exercise")), str)
            and exercise_name in ladder
        ]
        current = max(0, min(len(ladder)-1, max(explicit_variations or [0])))
        nxt = min(current + 1, len(ladder)-1)
        return {"exercise": exercise, "next": ladder[nxt], "upgrade": nxt > current,
                "reason": f"Target {target} achieved on consecutive days; try the next variation if form is comfortable."}
    return {"exercise": exercise, "next": ladder[0], "upgrade": False,
            "reason": f"Target {target} not yet achieved on two consecutive days."}
