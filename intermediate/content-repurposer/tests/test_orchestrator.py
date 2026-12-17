from agents.orchestrator import RepurposeOrchestrator
def test_full_parallel_pipeline():
    text = "Most writers fail because they never finish. Finish a bad draft first. " * 5
    r = RepurposeOrchestrator().run(text)
    assert "tweet" in r and "youtube" in r and "instagram" in r
    assert "Repurposed Content" in r["combined"]
def test_rejects_short():
    try:
        RepurposeOrchestrator().run("hi")
        assert False
    except ValueError:
        assert True
