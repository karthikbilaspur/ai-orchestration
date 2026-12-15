# 6. E-commerce Support Agent

Customer message in -> Intent -> Policy Checker -> Reply Drafter -> Escalation if angry / refund > ₹1000.

 What it does

1. Intent Agent - Classifies: Refund / Tracking / Complaint / Product Question / Exchange
2. Policy Checker Agent - Checks YOUR policy doc (data/policy.txt): Is refund allowed? Within 7 days? With bill?
3. Sentiment Agent - Angry / Neutral / Happy - angry = escalate even if policy allows
4. Reply Drafter Agent - Drafts reply using policy + order info. Never promises refund it can't approve.
5. Orchestrator - Intent -> Policy + Sentiment (parallel) -> Escalate? -> Draft / Escalate

 Escalation Rules (in code, not just prompt)

- Refund amount > ₹1000 -> ESCALATE to human
- Sentiment = Angry + Complaint -> ESCALATE
- Policy says NO -> Reply with polite NO + alternative, no escalate unless angry

 Setup

```bash
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```

 Run Tests

```bash
pytest -v
```

 Structure

```text

app.py - Support Dashboard: Message -> Verdict -> Draft
agents/
  intent_agent.py
  policy_checker.py
  sentiment_agent.py
  reply_drafter.py
  orchestrator.py
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
  rules.py - escalation rules (single source of truth)
tests/
  test_intent_agent.py
  test_policy_checker.py
  test_escalation.py
  test_orchestrator.py
data/
  policy.txt - sample return / refund policy
  sample_messages.json - 6 sample customer messages
log.md, README.md, requirements.txt
```

 How to use

1. Use sample messages OR type your own: "I want refund of 2000, product broken, very angry"
2. Click Process
3. See: Intent, Policy verdict, Sentiment, ESCALATE or DRAFT

 Notes

- DEMO_MODE=true works without API key
- Change ESCALATION_THRESHOLD in .env to change ₹ limit
