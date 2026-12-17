from typing import cast

from agents.tweet_agent import TweetAgent


def test_tweet_returns_thread():
    out = TweetAgent().run("Writers fail because they never finish. Finish bad draft first. " * 5)
    count = cast(int, out["count"])
    raw = cast(str, out["raw"])

    assert count >= 3
    assert len(raw) > 20
