import re
from typing import Optional

from agents.llm_client import LLMClient
from agents.prompts import EVALUATOR_SYSTEM
from utils.scorer import parse_scores


class Evaluator:
    def __init__(self, client: Optional[LLMClient] = None):
        self.client = client or LLMClient()
    def run(self, question: str, answer: str) -> dict[str, object]:
        if len(answer.strip()) < 30:
            return {"scores": {"clarity": 2, "proof": 2, "confidence": 2, "total": 6}, "feedback": "Too short. Add a specific example with numbers.", "raw": "Too short"}
        raw = self.client.complete(EVALUATOR_SYSTEM, f"Q: {question}\nA: {answer}")
        if self.client.demo:
            has_num = bool(re.search(r"\d+", answer))
            has_example = any(w in answer.lower() for w in ["for example", "when i", "i wrote", "i did", "result"])
            clarity = 8 if len(answer)>120 else 6
            proof = 8 if (has_num and has_example) else 5 if has_example else 3
            confidence = 7 if "i" in answer.lower() else 5
            scores = {"clarity": clarity, "proof": proof, "confidence": confidence, "total": clarity+proof+confidence}
            feedback = "Good: specific example. Missing: numbers / result - add what happened after." if proof<7 else "Good: specific + proof. Missing: tighten to 90 seconds."
            return {"scores": scores, "feedback": feedback, "raw": raw}
        scores = parse_scores(raw)
        return {"scores": scores, "feedback": raw, "raw": raw}
