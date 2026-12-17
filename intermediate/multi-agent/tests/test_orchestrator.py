from agents.orchestrator import DebateOrchestrator
def test_full():
    r = DebateOrchestrator().run("Should writers use AI?")
    assert len(r["debates"])==3
    assert r["winner"] in ["Pro","Con","Practical"]
    assert "Moderator" in r["transcript"]
def test_rejects_short():
    try:
        DebateOrchestrator().run("hi"); assert False
    except ValueError: assert True
