from agents.deduper import Deduper

def test_removes_duplicate_url():
    stories: list[dict[str, object]] = [{"title":"A","url":"x","text":"hello world"},{"title":"A","url":"x","text":"hello world"}]
    uniq, removed = Deduper().run(stories)
    assert len(uniq)==1 and removed==1

def test_keeps_different():
    stories: list[dict[str, object]] = [{"title":"A","url":"x","text":"hello world"},{"title":"B","url":"y","text":"completely different text here"}]
    uniq, _ = Deduper().run(stories)
    assert len(uniq)==2
