import re

def parse_scores(text: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for key in ["logic","evidence","clarity"]:
        m=re.search(rf"{key}\s*:\s*(\d+)", text, re.I)
        out[key]=max(1,min(10,int(m.group(1)) if m else 5))
    out["total"]=sum(out.values())
    return out
def pick_winner(scores: dict[str, dict[str, int]]) -> str:
    return max(scores, key=lambda k: scores[k]["total"])
