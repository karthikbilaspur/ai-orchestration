import pytest
from agents.logger_agent import LoggerAgent

def test_add_and_filter():
    agent = LoggerAgent([])
    agent.add({"date":"2026-12-01","type":"workout","exercise":"Squat","value":10,"unit":"reps"})
    assert len(agent.get_workouts()) == 1

def test_reject_negative_value():
    agent = LoggerAgent([])
    with pytest.raises(ValueError):
        agent.add({"date":"2026-12-01","type":"food","exercise":"Lunch","value":-2})

def test_reject_bad_date():
    with pytest.raises(ValueError):
        LoggerAgent([]).add({"date":"yesterday","type":"workout","exercise":"Squat","value":2})
