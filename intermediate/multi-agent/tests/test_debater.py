from agents.debater import Debater
def test_three_roles():
    for role in ["Pro", "Con", "Practical"]:
        out = Debater().run("Should writers use AI?", role)
        assert out["role"] == role
        assert isinstance(out["words"], (int, float)) and out["words"] > 20
