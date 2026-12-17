LADDER = {
    "High Plank": ["High Plank", "Shoulder-tap Plank", "Plank with Leg Lift", "Plank to Pushup"],
    "Wall Pushup": ["Wall Pushup", "Knee Pushup", "Full Pushup", "Diamond Pushup"],
    "Squat": ["Bodyweight Squat", "Jump Squat", "Bulgarian Split Squat", "Pistol Squat"],
}
TARGETS = {"High Plank": 90, "Wall Pushup": 15, "Squat": 20}
def next_variation(exercise: str, logs: list[dict[str, object]]) -> dict[str, object]:
    ladder = LADDER.get(exercise)
    if not ladder:
        return {"exercise": exercise, "next": exercise, "upgrade": False, "reason": "No ladder for this exercise"}
    target = TARGETS.get(exercise, 999)
    hits = sum(
        1
        for l in logs
        if l.get("exercise") == exercise
        and isinstance(value := l.get("value", 0), (int, float))
        and value >= target
    )
    if hits >= 2:
        return {"exercise": exercise, "next": ladder[1], "upgrade": True, "reason": f"Hit {target} {hits}x - time to go harder, not longer"}
    return {"exercise": exercise, "next": ladder[0], "upgrade": False, "reason": f"Hit target {hits}x - need 2x to upgrade"}
