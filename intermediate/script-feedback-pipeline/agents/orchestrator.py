import time
from typing import Any, Optional, cast

from agents.summarizer import SummarizerAgent
from agents.critic import CriticAgent
from agents.fixer import FixerAgent
from utils.logger import log

class ScriptFeedbackOrchestrator:
    """Sequential orchestration: Summarizer -> Critic -> Fixer"""
    def __init__(self, client: Optional[Any] = None):
        self.summarizer = SummarizerAgent(client)
        self.critic = CriticAgent(client)
        self.fixer = FixerAgent(client)

    def run(self, script_text: str, focus: str = "All") -> dict[str, Any]:
        start = time.time()
        log(f"Orchestrator started - input_len={len(script_text)} chars, focus={focus}")
        summary = cast(dict[str, Any], cast(Any, self.summarizer).run(script_text))
        log("Summarizer done")
        critic = cast(dict[str, Any], self.critic.run(script_text, summary["raw"], focus))
        log(f"Critic done - scores={critic['scores']}")
        fixer = cast(dict[str, Any], self.fixer.run(script_text, critic["raw"]))
        log("Fixer done")
        final = self._build_final_notes(summary, critic, fixer)
        elapsed = round(time.time() - start, 1)
        log(f"Orchestrator done - total_time={elapsed}s")
        return {"summary": summary, "critic": critic, "fixer": fixer, "final_notes": final, "elapsed": elapsed}

    def _build_final_notes(
        self,
        summary: dict[str, Any],
        critic: dict[str, Any],
        fixer: dict[str, Any],
    ) -> str:
        return f"""# Script Feedback - Final Notes

## Summary
{summary['raw']}

## Scores
{critic['scores']}

## Critic Notes
{critic['raw']}

## Suggested Fixes
{fixer['raw']}
"""
