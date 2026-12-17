from agents.llm_client import LLMClient
from agents.prompts import REPORTER_SYSTEM


class Reporter:
    def __init__(self, client: LLMClient | None = None): self.client = client or LLMClient()
    def run(self, logs: list[dict[str, object]], streak: dict[str, object], check: dict[str, object], progress: list[dict[str, object]]) -> str:
        if self.client.demo:
            ups = [p for p in progress if p["upgrade"]]
            lines = ["# 📊 Weekly Report\n", f"- Workouts: {streak['total_workouts']} | Workout days: {streak['workout_days']} | Consistency: {streak['consistency']}%", f"- Current streak: {streak['current']} days | Longest: {streak['longest']} days", f"- Plan: {check['message']}"]
            if ups:
                lines.append("\n## ⬆️ Time to Upgrade")
                for u in ups: lines.append(f"- {u['exercise']} -> **{u['next']}** - {u['reason']}")
            else:
                lines.append("\n## Keep Going - hit target 2x to upgrade")
            lines.append("\n## Next Week Plan: 5 sessions - Plank variation + Pushup variation, alternate days. Rest 2 days.")
            return "\n".join(lines)
        return self.client.complete(REPORTER_SYSTEM, f"Logs: {logs} Streak: {streak}")
