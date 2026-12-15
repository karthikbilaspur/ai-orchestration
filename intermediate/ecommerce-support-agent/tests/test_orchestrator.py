from agents.orchestrator import SupportOrchestrator
import pathlib
def test_escalate_flow():
    policy=pathlib.Path("data/policy.txt").read_text(encoding="utf-8")
    o: dict[str, str | int | bool]={"customer":"Rahul","message":"I want refund of 2000, product broken, very angry","amount":2000,"days_since_delivery":2,"has_bill":True}
    r=SupportOrchestrator(policy_text=policy).run(o)
    assert r["verdict"]=="ESCALATE"
def test_draft_flow():
    policy=pathlib.Path("data/policy.txt").read_text(encoding="utf-8")
    o: dict[str, str | int | bool]={"customer":"Priya","message":"Where is my order?","amount":0,"days_since_delivery":4,"has_bill":True}
    r=SupportOrchestrator(policy_text=policy).run(o)
    assert r["verdict"]=="DRAFT REPLY"
