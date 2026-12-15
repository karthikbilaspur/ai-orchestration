from typing import Callable, cast

from utils import rules

_typed_should_escalate = cast(
    Callable[..., tuple[bool, str]],
    rules.should_escalate,
)


def test_high_amount():
    esc, _ = _typed_should_escalate("Refund", 2000, "Neutral", "ALLOWED", threshold=1000)
    assert esc is True


def test_low_amount_no_escalate():
    esc, _ = _typed_should_escalate("Refund", 500, "Neutral", "ALLOWED", threshold=1000)
    assert esc is False


def test_angry_escalates():
    esc, _ = _typed_should_escalate("Complaint", 500, "Angry", "ALLOWED", threshold=1000)
    assert esc is True
