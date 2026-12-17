class Checker:
    def run(self, logs: list[dict[str, str]], plan: dict[str, list[dict[str, str]]]) -> dict[str, object]:
        planned = plan.get("weekly_plan", [])
        # Simple: planned exercises vs done exercises
        done_ex = set(l.get("exercise") for l in logs if l.get("type")=="workout")
        planned_ex = set(p.get("exercise") for p in planned)
        done = len(planned_ex & done_ex)
        missed = list(planned_ex - done_ex)
        return {"planned": len(planned), "planned_exercises": list(planned_ex), "done_exercises": list(done_ex), "missed": missed, "message": f"Planned {len(planned)} sessions, did {done} exercise types. Missed: {missed or 'None'}"}
