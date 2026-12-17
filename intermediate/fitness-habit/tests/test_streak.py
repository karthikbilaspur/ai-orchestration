from agents.streak_agent import StreakAgent
def test_streak():
    logs=[{"date":"2026-12-01","type":"workout"},{"date":"2026-12-02","type":"workout"},{"date":"2026-12-04","type":"workout"}]
    out = StreakAgent().run(logs)
    assert out["longest"]==2 and out["workout_days"]==3
