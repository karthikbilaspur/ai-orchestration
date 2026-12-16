from agents.summarizer import Summarizer
def test_brief():
    stories=[{"title":"T1","source":"S","text":"Text one"}]
    out = Summarizer().run("AI", stories)
    assert "AI" in out["brief"] and "Why it matters" in out["brief"]
