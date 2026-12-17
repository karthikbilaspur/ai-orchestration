import time, concurrent.futures
from agents.debater import Debater
from agents.moderator import Moderator
from agents.judge import Judge
from utils.logger import log
class DebateOrchestrator:
    def __init__(self, client=None):
        self.debater = Debater(client); self.moderator = Moderator(client); self.judge = Judge(client)
    def run(self, topic: str) -> dict:
        start = time.time()
        log(f"Orchestrator started - topic='{topic}'")
        if len(topic.strip()) < 5: raise ValueError("Enter a topic (at least 5 characters)")
        roles = ["Pro", "Con", "Practical"]
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
            futs = {r: ex.submit(self.debater.run, topic, r) for r in roles}
            debates = {r: f.result() for r,f in futs.items()}
        log("Debaters done - 3 arguments")
        mod = self.moderator.run(debates)
        log("Moderator done")
        judged = self.judge.judge_all(debates)
        log(f"Judge done - Winner={judged['winner']}")
        transcript = self._build_transcript(topic, debates, mod, judged)
        return {"topic": topic, "debates": debates, "moderator": mod, "judged": judged, "winner": judged["winner"], "transcript": transcript, "elapsed": round(time.time()-start,1)}
    def _build_transcript(self, topic, debates, mod, judged):
        lines = [f"# Debate - {topic}\n"]
        for r in ["Pro", "Con", "Practical"]:
            lines.append(f"## {r} ({judged['scored'][r]['scores']['total']}/30)\n" + debates[r]["argument"] + "\n")
        lines.append(f"## Moderator\n{mod['summary']}\n")
        lines.append(f"## 🏆 Judge Verdict: {judged['winner']} wins")
        return "\n".join(lines)
