from agents.llm_client import LLMClient
from agents.prompts import JUDGE_SYSTEM
from utils.scorer import parse_scores, pick_winner
class Judge:
    def __init__(self, client=None): self.client = client or LLMClient()
    def score_one(self, debate: dict) -> dict:
        raw = self.client.complete(JUDGE_SYSTEM, debate["argument"])
        scores = parse_scores(raw)
        if self.client.demo:
            # Practical wins in demo - most usable argument
            table = {"Pro": {"logic": 8, "evidence": 7, "clarity": 9, "total": 24}, "Con": {"logic": 8, "evidence": 7, "clarity": 7, "total": 22}, "Practical": {"logic": 9, "evidence": 8, "clarity": 9, "total": 26}}
            scores = table.get(debate["role"], {"logic": 7, "evidence": 7, "clarity": 7, "total": 21})
        return {**debate, "scores": scores, "judge_raw": raw}
    def judge_all(self, debates: dict) -> dict:
        scored = {k: self.score_one(v) for k,v in debates.items()}
        scores_map = {k: v["scores"] for k,v in scored.items()}
        winner = pick_winner(scores_map)
        return {"scored": scored, "winner": winner, "scores": scores_map}
