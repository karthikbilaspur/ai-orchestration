class LoggerAgent:
    def __init__(self, logs: list[dict[str, object]] | None = None):
        self.logs = logs or []
    def add(self, entry: dict[str, object]) -> dict[str, object]:
        entry = {**entry}
        self.logs.append(entry)
        return entry
    def get_workouts(self) -> list[dict[str, object]]:
        return [l for l in self.logs if l.get("type") == "workout"]
    def get_food(self) -> list[dict[str, object]]:
        return [l for l in self.logs if l.get("type") == "food"]
    def total_calories(self, date: str | None = None) -> int:
        items = self.get_food()
        if date:
            items = [i for i in items if i.get("date") == date]

        total = 0
        for item in items:
            value = item.get("value", 0)
            if isinstance(value, (int, float)):
                total += int(value)
        return total
