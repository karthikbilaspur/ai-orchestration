from agents.instagram_agent import InstagramAgent
def test_insta_returns_caption():
    out = InstagramAgent().run("Story about never giving up. " * 5)
    assert "#" in out["raw"] or len(out["raw"]) > 20
