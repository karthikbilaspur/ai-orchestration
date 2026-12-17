from agents.improver import Improver
def test_star():
    out = Improver().run("Q", "I wrote a scene")
    assert "STAR" in out["improved"]
