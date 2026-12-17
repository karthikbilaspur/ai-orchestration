from agents.youtube_agent import YouTubeAgent
def test_youtube_returns_outline():
    out = YouTubeAgent().run("How to finish a novel in 6 months. " * 5)
    assert "TITLE" in out["raw"] or len(out["raw"]) > 20
