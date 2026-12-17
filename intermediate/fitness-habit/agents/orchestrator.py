import time
from typing import Any, cast

from agents.logger_agent import LoggerAgent
from agents.streak_agent import StreakAgent
from agents.checker import Checker
from agents.progression_agent import ProgressionAgent
from agents.reporter import Reporter
from utils.logger import log


class FitnessOrchestrator:
    def __init__(
        self,
        logs: list[dict[str, Any]] | None = None,
        plan: dict[str, Any] | None = None,
        client: Any | None = None,
    ):
        self.logger_agent = LoggerAgent(logs or [])
        self.streak = StreakAgent(); self.checker = Checker(); self.prog = ProgressionAgent(); self.reporter = Reporter(client)
        self.plan = plan or {"weekly_plan": []}
    def run(self) -> dict[str, Any]:
        start = time.time()
        logs = self.logger_agent.logs
        log(f"Orchestrator started - logs={len(logs)}")
        streak = self.streak.run(logs)
        check = self.checker.run(cast(list[dict[str, str]], logs), self.plan)
        progress = self.prog.run(logs)
        report = self.reporter.run(logs, cast(dict[str, object], streak), check, progress)
        log(f"Streak: current={streak['current']} longest={streak['longest']} consistency={streak['consistency']}%")
        return {"logs": logs, "streak": streak, "check": check, "progress": progress, "report": report, "elapsed": round(time.time()-start,1)}
    def add_log(self, entry: dict[str, Any]) -> dict[str, Any]:
        return self.logger_agent.add(entry)
