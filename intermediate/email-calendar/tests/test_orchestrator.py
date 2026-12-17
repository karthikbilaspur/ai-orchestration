from agents.orchestrator import EmailCalendarOrchestrator
import json, pathlib
def test_full():
    emails=json.loads(pathlib.Path("data/sample_emails.json").read_text(encoding="utf-8"))
    meetings=json.loads(pathlib.Path("data/sample_calendar.json").read_text(encoding="utf-8"))
    r=EmailCalendarOrchestrator().run(emails, meetings)
    assert r["counts"]["Urgent"]>=1
    assert len(r["drafts"])>=1
    assert "urgent" in r["summary"]
