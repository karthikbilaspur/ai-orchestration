from agents.moderator import Moderator
def test_summary():
    debates={"Pro":{"argument":"pro text"},"Con":{"argument":"con text"},"Practical":{"argument":"practical text"}}
    out = Moderator().run(debates)
    assert "AGREE" in out["summary"] and "DISAGREE" in out["summary"]
