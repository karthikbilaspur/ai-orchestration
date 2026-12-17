from agents.orchestrator import ScriptFeedbackOrchestrator

def test_full_pipeline():
    script = "INT. CAFE - NIGHT\nARYA looks at phone. Message: Dont come home.\nKABIR enters.\n" * 3
    result = ScriptFeedbackOrchestrator().run(script, "All")
    assert "summary" in result
    assert "critic" in result
    assert "fixer" in result
    assert "final_notes" in result
    assert result["critic"]["scores"]["structure"] >= 1
    assert "# Script Feedback" in result["final_notes"]
