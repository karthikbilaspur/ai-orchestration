import re
def parse_scores(text: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for key in ["clarity","proof","confidence"]:
        m=re.search(rf"{key}\s*:\s*(\d+)", text, re.I)
        out[key]=max(1,min(10,int(m.group(1)) if m else 5))
    out["total"]=sum(out.values())
    return out
def has_star(text: str) -> dict[str, bool]:
    low=text.lower()
    return {"situation": "situation" in low or "when" in low, "task": "task" in low or "needed" in low, "action": "action" in low or "i did" in low or "i wrote" in low, "result": "result" in low or "resulted" in low or "%" in text}
from typing import TypedDict

class Scores(TypedDict):
    clarity: int
    proof: int
    confidence: int
    total: int

class ScoredResult(TypedDict):
    scores: Scores

class AverageReport(TypedDict):
    avg: dict[str, float] | int
    weakest: str
    total_avg: float

def average_report(results: list[ScoredResult]) -> AverageReport:
    if not results:
        return {"avg": 0, "weakest": "None", "total_avg": 0.0}

    avg: dict[str, float] = {}
    for key in ("clarity", "proof", "confidence"):
        total = 0
        for result in results:
            scores: Scores = result["scores"]
            total += scores[key]  # type: ignore[literal-required]
        avg[key] = round(total / len(results), 1)

    weakest = min(avg, key=lambda k: avg[k])
    total_avg = round(sum(result["scores"]["total"] for result in results) / len(results), 1)
    return {"avg": avg, "weakest": weakest, "total_avg": total_avg}
