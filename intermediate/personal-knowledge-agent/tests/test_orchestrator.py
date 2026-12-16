from agents.orchestrator import KnowledgeOrchestrator
DOCS = {"notes.txt": "Kabir is 34, afraid of confrontation. Arya is 30, sharp and direct."}
def test_full_pipeline():
    r = KnowledgeOrchestrator(DOCS).run("What is Kabir afraid of?")
    assert r["found"] is True
    assert "Kabir" in r["answer"]
def test_not_in_docs_flow():
    r = KnowledgeOrchestrator(DOCS).run("What is quantum physics?")
    assert r["found"] is False
def test_followup_memory():
    orch = KnowledgeOrchestrator(DOCS)
    orch.run("What is Kabir afraid of?")
    r = orch.run("What about Arya?")
    assert r["found"] is True
    assert len(orch.memory.history) == 2
