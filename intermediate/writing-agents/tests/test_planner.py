from agents.planner import PlannerAgent

def test_planner_returns_4_queries():
    qs = PlannerAgent().run("Maratha navy")
    assert len(qs) == 4
    assert all("Maratha navy" in q for q in qs)

def test_planner_rejects_short():
    try:
        PlannerAgent().run("ab")
        assert False
    except ValueError:
        assert True

def test_parse_fallback():
    qs = PlannerAgent.parse_queries("garbage with no numbers", "Test Topic")
    assert len(qs) == 4
