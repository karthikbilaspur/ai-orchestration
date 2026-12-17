import re
def parse_scores(text: str) -> dict:
    out={}
    for key in ["logic","evidence","clarity"]:
        m=re.search(rf"{key}\s*:\s*(\d+)", text, re.I)
        out[key]=max(1,min(10,int(m.group(1)) if m else 5))
    out["total"]=sum(out.values())
    return out
def pick_winner(scores: dict) -> str:
    return max(scores, key=lambda k: scores[k]["total"])
