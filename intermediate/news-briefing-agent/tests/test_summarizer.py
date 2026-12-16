from agents.summarizer import Summarizer
def test_brief():
    stories=[{"title":"T1","source":"S","text":"Text one"}]
    out = Summarizer().run("AI", stories)
    brief = str(out["brief"])
    assert "AI" in brief and "Why it matters" in brief
