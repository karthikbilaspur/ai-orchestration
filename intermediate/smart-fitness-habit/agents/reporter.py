from typing import Any

from utils.reports import build_report

class Reporter:
    def run(self, logs: list[dict[str, Any]], plan: dict[str, Any], period: str, start: Any, end: Any) -> str:
        return build_report(logs, plan, period, start, end)
