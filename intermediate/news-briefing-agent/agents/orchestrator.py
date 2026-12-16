import time, concurrent.futures
from typing import Any, cast
from agents.fetcher import Fetcher
from agents.deduper import Deduper
from agents.summarizer import Summarizer
from agents.digest_builder import DigestBuilder
from utils.logger import log
class BriefingOrchestrator:
    def __init__(self, client: Any = None):
        self.fetcher = Fetcher()
        self.deduper = Deduper()
        self.summarizer = Summarizer(client)
        self.builder = DigestBuilder()
    def run(self, topics: list[str]) -> dict[str, Any]:
        start = time.time()
        topics = [t.strip() for t in topics if t.strip()][:4]
        if len(topics) < 1: raise ValueError("Pick at least 1 topic")
        log(f"Orchestrator started - topics={topics}")
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            futs = {t: ex.submit(self.fetcher.fetch_one, t) for t in topics}
            fetched = {t: f.result() for t, f in futs.items()}
        total = sum(len(v) for v in fetched.values())
        log(f"Fetcher done - total_stories={total}")
        per_topic = {}
        total_removed = 0
        for t, stories in fetched.items():
            uniq, removed = self.deduper.run(cast(list[dict[str, object]], stories))
            per_topic[t] = uniq; total_removed += removed
        log(f"Deduper: removed {total_removed}")
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            futs = {t: ex.submit(self.summarizer.run, t, cast(list[dict[str, str]], per_topic[t])) for t in topics}
            briefs = [futs[t].result() for t in topics]
        log(f"Summarizer: briefs={len(briefs)}")
        digest = self.builder.run(cast(list[dict[str, str]], briefs))
        return {"topics": topics, "fetched": fetched, "per_topic": per_topic, "briefs": briefs, "digest": digest, "removed": total_removed, "elapsed": round(time.time()-start,1)}
