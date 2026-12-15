from agents.rewriter import Rewriter
def test_rewriter_returns_3():
    qs = Rewriter().run("Who led Maratha navy?")
    assert len(qs)==3 and qs[0]=="Who led Maratha navy?"
