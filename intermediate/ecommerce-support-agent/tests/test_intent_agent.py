from agents.intent_agent import IntentAgent
def test_refund():
    assert IntentAgent().run("I want refund")["intent"]=="Refund"
def test_tracking():
    assert IntentAgent().run("Where is my order?")["intent"]=="Tracking"
def test_product():
    assert IntentAgent().run("Is this shirt cotton?")["intent"]=="Product Question"
