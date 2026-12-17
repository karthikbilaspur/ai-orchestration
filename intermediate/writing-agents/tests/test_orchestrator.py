from agents.orchestrator import ResearchOrchestrator

def test_full_pipeline():
    result = ResearchOrchestrator().run("Mumbai chawl in 1980s")
    assert len(result["queries"]) == 4
    assert "brief" in result
    assert "search_results" in result
    assert result["elapsed"] >= 0
    assert "Writer Brief" in result["brief"]["raw"] or len(result["brief"]["raw"]) > 50
