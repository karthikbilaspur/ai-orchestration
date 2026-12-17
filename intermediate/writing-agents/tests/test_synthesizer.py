from agents.synthesizer import SynthesizerAgent

def test_synthesizer_returns_brief():
    fake: dict[str, list[dict[str, object]]] = {"q1": [{"title": "T1", "snippet": "Fact about navy", "url": "https://example.com"}]}
    out = SynthesizerAgent().run("Maratha navy", fake)
    assert "Writer Brief" in out["raw"] or len(out["raw"]) > 50
    assert "brief" in out
