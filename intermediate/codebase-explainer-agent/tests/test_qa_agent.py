from agents.scanner import Scanner
from agents.qa_agent import QAAgent
def test_found():
    scanned = Scanner().run("data/sample_repo")
    out = QAAgent(scanned).run("Where is login?")
    assert out["found"] is True and out["file"]=="auth.py"
def test_not_found():
    scanned = Scanner().run("data/sample_repo")
    out = QAAgent(scanned).run("Where is payment?")
    assert out["found"] is False
