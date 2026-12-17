from calendar import monthrange
from datetime import date, timedelta
from pathlib import Path
from collections import Counter
from typing import Any

def period_bounds(period: str, anchor: date):
    if period == "daily":
        return anchor, anchor
    if period == "weekly":
        start = anchor - timedelta(days=anchor.weekday())
        return start, start + timedelta(days=6)
    if period == "monthly":
        return anchor.replace(day=1), anchor.replace(day=monthrange(anchor.year, anchor.month)[1])
    if period == "quarterly":
        first_month = ((anchor.month - 1) // 3) * 3 + 1
        start = date(anchor.year, first_month, 1)
        last_month = first_month + 2
        end = date(anchor.year, last_month, monthrange(anchor.year, last_month)[1])
        return start, end
    raise ValueError("Period must be daily, weekly, monthly or quarterly.")

def build_report(logs: list[dict[str, Any]], plan: dict[str, Any], period: str, start: date, end: date) -> str:
    rows: list[dict[str, Any]] = []
    for item in logs:
        try:
            day = date.fromisoformat(item.get("date", ""))
        except ValueError:
            continue
        if start <= day <= end:
            rows.append(item)
    counts = Counter(x.get("type", "other") for x in rows)
    workouts = [x for x in rows if x.get("type") == "workout"]
    calories = sum(float(x.get("value", 0)) for x in rows if x.get("type") == "food")
    water = sum(float(x.get("value", 0)) for x in rows if x.get("type") == "water")
    sleep = [float(x.get("value", 0)) for x in rows if x.get("type") == "sleep"]
    exercise_counts = Counter(x.get("exercise", "Unknown") for x in workouts)
    lines = [
        f"# {period.title()} Fitness & Habit Report",
        "",
        f"**Period:** {start.isoformat()} to {end.isoformat()}",
        "",
        "## Summary",
        f"- Total entries: {len(rows)}",
        f"- Workout entries: {len(workouts)}",
        f"- Food entries: {counts.get('food', 0)}",
        f"- Water entries: {counts.get('water', 0)}",
        f"- Sleep entries: {counts.get('sleep', 0)}",
        f"- Habit completions: {counts.get('habit', 0)}",
        f"- Calories logged: {calories:.0f} kcal",
        f"- Water logged: {water:.0f} ml",
        f"- Average sleep (logged nights): {(sum(sleep)/len(sleep)) if sleep else 0:.1f} hours",
        "",
        "## Workout breakdown",
    ]
    if exercise_counts:
        lines.extend([f"- {name}: {count} session(s)" for name, count in sorted(exercise_counts.items())])
    else:
        lines.append("- No workouts recorded in this period.")
    lines += ["", "## Activity log"]
    if rows:
        for item in sorted(rows, key=lambda x: (x.get("date", ""), x.get("type", ""))):
            note = f" — {item.get('notes')}" if item.get("notes") else ""
            lines.append(f"- {item.get('date')} · {item.get('type')} · {item.get('exercise')} · {item.get('value')} {item.get('unit','')}{note}")
    else:
        lines.append("- No entries recorded in this period.")
    lines += ["", "## Plan", f"- Weekly plan items configured: {len(plan.get('weekly_plan', []))}",
              "", "## Coach notes", "- Review consistency and increase workout difficulty gradually only when technique feels controlled.",
              "- This report reflects logged data; unrecorded activity is not included.", ""]
    return "\n".join(lines)

def save_report(content: str, filename: str, folder: str = "md-report") -> str:
    path = Path(folder) / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return str(path)
