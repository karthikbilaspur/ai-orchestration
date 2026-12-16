from agents.fetcher import Fetcher
def test_fetch():
    out = Fetcher().fetch_one("AI")
    assert len(out) >= 1
