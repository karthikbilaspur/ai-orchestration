from agents.orchestrator import BriefingOrchestrator
def test_full():
    r = BriefingOrchestrator().run(["AI", "Fitness"])
    assert len(r["briefs"])==2
    assert "Morning Briefing" in r["digest"]
def test_caps_at_4():
    r = BriefingOrchestrator().run(["AI","Fitness","Indian Cinema","Maratha History","Extra"])
    assert len(r["briefs"])==4
