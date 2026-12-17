from typing import Callable, cast

from agents.judge import Judge
from utils.scorer import parse_scores, pick_winner
def test_parse():
    s = parse_scores("Logic: 8/10 | Evidence: 7/10 | Clarity: 9/10")
    assert s["total"]==24
def test_pick():
    assert pick_winner({"A":{"total":10},"B":{"total":20}})=="B"
def test_judge_all():
    debates: dict[str, dict[str, str]]={"Pro":{"role":"Pro","argument":"x"},"Con":{"role":"Con","argument":"y"},"Practical":{"role":"Practical","argument":"z"}}
    judge_all = cast(Callable[[dict[str, dict[str, str]]], dict[str, object]], getattr(Judge(), "judge_all"))
    out: dict[str, object] = judge_all(debates)
    assert out["winner"] in debates
