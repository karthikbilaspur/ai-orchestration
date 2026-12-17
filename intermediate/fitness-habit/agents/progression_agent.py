from typing import Any

from utils.progression import next_variation


class ProgressionAgent:
    def run(self, logs: list[dict[str, Any]]) -> list[dict[str, Any]]:
        exercises = sorted({
            exercise
            for log in logs
            if log.get("type") == "workout"
            and isinstance(exercise := log.get("exercise"), str)
        })
        return [next_variation(exercise, logs) for exercise in exercises]
