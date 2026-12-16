from agents.orchestrator import CodebaseOrchestrator
def test_full():
    orch = CodebaseOrchestrator()
    r = orch.run("data/sample_repo")
    assert r["scanned"]["file_count"]>=3
    ans = orch.ask("Where is login?")
    assert ans["found"] is True
