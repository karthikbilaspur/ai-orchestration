# Run Log - E-commerce Support Agent

## Sample Run - 2026-12-07 21:15:10
```
[21:15:10] INFO - App started - E-commerce Support v1.0
[21:15:10] INFO - DEMO_MODE=True - Threshold=1000
[21:15:18] INFO - Orchestrator started - msg='I want refund of 2000, product broken, very angry'
[21:15:18] INFO - IntentAgent: Refund
[21:15:18] INFO - PolicyChecker: Refund allowed if within 7 days + bill - Order is Day 2 + has bill = ALLOWED
[21:15:18] INFO - SentimentAgent: Angry (words: angry, broken, very)
[21:15:18] INFO - Rules: amount 2000 > 1000 -> ESCALATE
[21:15:18] INFO - Rules: angry + complaint -> ESCALATE
[21:15:18] INFO - Verdict: ESCALATE TO HUMAN - do not auto-reply
[21:15:25] INFO - Orchestrator started - msg='Where is my order?'
[21:15:25] INFO - Intent: Tracking | Policy: N/A | Sentiment: Neutral
[21:15:25] INFO - Verdict: DRAFT REPLY
```

## Test Run
```
pytest -v
4 passed
```
[17:15:55] INFO - Orchestrator started - msg='I want refund of 2000, product broken, very angry, arrived y'
[17:15:56] INFO - Intent: Refund
[17:15:56] INFO - Policy: ALLOWED | Sentiment: Angry
[17:15:56] INFO - Verdict: ESCALATE - ['Refund amount 2000 > threshold 1000', 'Angry customer + Complaint/Refund']
[17:16:41] INFO - Orchestrator started - msg='Where is my order? It has been 4 days'
[17:16:41] INFO - Intent: Tracking
[17:16:41] INFO - Policy: N/A | Sentiment: Neutral
[17:16:41] INFO - Verdict: DRAFT REPLY
[17:17:36] INFO - Orchestrator started - msg='I want refund after 20 days, no bill, I just don't like it'
[17:17:36] INFO - Intent: Refund
[17:17:36] INFO - Policy: DENIED | Sentiment: Neutral
[17:17:36] INFO - Verdict: DRAFT REPLY
