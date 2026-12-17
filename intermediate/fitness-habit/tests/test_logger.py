from agents.logger_agent import LoggerAgent
def test_add():
    la = LoggerAgent([])
    la.add({"date":"2026-12-07","type":"workout","exercise":"High Plank","value":90,"unit":"sec"})
    assert len(la.get_workouts())==1
def test_calories():
    la = LoggerAgent([{"date":"2026-12-07","type":"food","exercise":"Lunch","value":650,"unit":"kcal"}])
    assert la.total_calories("2026-12-07")==650
