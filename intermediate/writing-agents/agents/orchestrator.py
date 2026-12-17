import time
from typing import Any, cast

from agents.planner import PlannerAgent
from agents.searcher import Searcher
from agents.synthesizer import SynthesizerAgent
from utils.logger import log

class ResearchOrchestrator:
    """Planner -> Parallel Search -> Synthesizer"""
    def __init__(self, client: Any | None = None):
        self.planner = PlannerAgent(client)
        self.searcher = Searcher(client)
        self.synthesizer = SynthesizerAgent(client)

    def run(self, topic: str) -> dict[str, Any]:
        start = time.time()
        log(f"Orchestrator started - topic='{topic}'")
        queries = self.planner.run(topic)
        log(f"Planner done - queries={len(queries)}")
        results = self.searcher.run_parallel(queries)
        total = sum(len(v) for v in results.values())
        log(f"Searcher done - total_results={total}")
        brief = cast(dict[str, Any], self.synthesizer.run(topic, cast(dict[str, Any], results)))
        log("Synthesizer done")
        elapsed = round(time.time() - start, 1)
        log(f"Orchestrator done - total_time={elapsed}s")
        return {"topic": topic, "queries": queries, "search_results": results, "brief": brief, "elapsed": elapsed}
