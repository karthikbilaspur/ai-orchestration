from typing import Any, Dict, List, Optional

from agents.logger_agent import LoggerAgent
from agents.streak_agent import StreakAgent
from agents.checker import Checker
from agents.progression_agent import ProgressionAgent

class FitnessOrchestrator:
    def __init__(
        self,
        logs: Optional[List[Dict[str, Any]]] = None,
        plan: Optional[Dict[str, Any]] = None
    ) -> None:
        self.logger_agent = LoggerAgent(logs)
        self.plan = plan or {"weekly_plan": []}
        self.streak_agent = StreakAgent()
        self.checker = Checker()
        self.progression_agent = ProgressionAgent()

    def add_log(self, entry: Dict[str, Any]) -> Any:
        return self.logger_agent.add(entry)

    def run(self) -> Dict[str, Any]:
        logs = self.logger_agent.logs
        return {
            "logs": logs,
            "streak": self.streak_agent.run(logs),
            "check": self.checker.run(logs, self.plan),
            "progress": self.progression_agent.run(logs)
        }
