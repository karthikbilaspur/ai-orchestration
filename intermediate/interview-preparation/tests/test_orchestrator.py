from agents.orchestrator import InterviewOrchestrator
def test_full():
    orch = InterviewOrchestrator()
    qs = orch.generate("JD", "Resume")
    assert len(qs)==10
    r = orch.answer_one(qs[0], "When I wrote 20 scripts, I missed 1 deadline, I fixed plan, result on time.")
    assert r["scores"]["total"]>0
    assert "STAR" in r["improved"]
    rep = orch.final_report()
    assert rep["weakest"] in ["clarity","proof","confidence"]
