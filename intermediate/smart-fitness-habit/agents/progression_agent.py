from typing import Any, Callable, cast

from utils.progression import next_variation as _next_variation

next_variation = cast(
    Callable[[str, list[dict[str, Any]]], dict[str, Any]], _next_variation
)

class ProgressionAgent:
    def run(self, logs: list[dict[str, Any]]) -> list[dict[str, Any]]:
        exercises: set[str] = set()
        for log in logs:
            exercise = log.get("exercise")
            if log.get("type") == "workout" and isinstance(exercise, str) and exercise:
                exercises.add(exercise)
        return [next_variation(ex, logs) for ex in sorted(exercises)]
