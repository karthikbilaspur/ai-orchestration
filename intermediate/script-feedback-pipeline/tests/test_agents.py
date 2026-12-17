from agents.summarizer import SummarizerAgent
from agents.critic import CriticAgent
from agents.fixer import FixerAgent

SAMPLE = "INT. ROOM - DAY\nARYA: We need to leave.\nKABIR: Not yet."

def test_summarizer_returns_raw():
    out = SummarizerAgent().run(SAMPLE * 5)
    assert "PREMISE" in out["raw"] or len(out["raw"]) > 10

def test_summarizer_rejects_short():
    try:
        SummarizerAgent().run("hi")
        assert False, "should have raised"
    except ValueError:
        assert True

def test_critic_parses_scores():
    scores = CriticAgent.parse_scores("Structure: 7/10 | Dialogue: 6/10 | Pacing: 8/10 | Stakes: 6/10")
    assert scores == {"structure": 7, "dialogue": 6, "pacing": 8, "stakes": 6}

def test_fixer_returns_rewrites():
    out = FixerAgent().run(SAMPLE, "Dialogue is on-the-nose")
    assert len(out["raw"]) > 10
