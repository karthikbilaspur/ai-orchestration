from datetime import date
from agents.streak_agent import StreakAgent

def test_current_and_longest_streak():
    logs = [{"date":"2026-12-15","type":"workout"},{"date":"2026-12-16","type":"workout"}]
    result = StreakAgent().run(logs, today=date(2026,12,17))
    assert result["current"] == 2
    assert result["longest"] == 2

def test_expired_streak():
    logs = [{"date":"2026-12-10","type":"workout"}]
    assert StreakAgent().run(logs, today=date(2026,12,17))["current"] == 0
