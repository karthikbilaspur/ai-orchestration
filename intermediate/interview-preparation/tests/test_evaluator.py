from typing import Any, cast

from agents.evaluator import Evaluator

def test_vague_low_proof():
    out = cast(dict[str, Any], Evaluator().run("Tell me about deadline", "I did stuff and it was good."))
    assert out["scores"]["proof"] <= 5


def test_good_high_proof():
    out = cast(dict[str, Any], Evaluator().run("Tell me about deadline", "When I wrote 20 scripts, I missed deadline by 1 day, I rewrote plan, result was on-time next 5 scripts."))
    assert out["scores"]["proof"] >= 7


def test_too_short():
    out = cast(dict[str, Any], Evaluator().run("Q", "hi"))
    assert out["scores"]["total"] < 10
