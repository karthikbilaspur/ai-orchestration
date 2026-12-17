# 4. Smart Email + Calendar Assistant

Reads Emails + Calendar -> Urgent emails, clash warnings -> Drafts replies -> You approve before anything sends.

 What it does

1. Email Classifier Agent - Classifies each email: Urgent / Reply Needed / FYI / Spam + reason
2. Calendar Checker Agent - Checks meetings today/tomorrow, finds clashes (overlapping times), finds free slots
3. Reply Drafter Agent - Drafts reply for Urgent + Reply Needed emails (polite, short, in your voice)
4. Rescheduler Agent - Suggests new time for clashed meeting using free slots
5. Orchestrator - Classify (parallel) -> Calendar -> Drafts -> Summary: "3 urgent, 1 clash"

 Safety Rule (IMPORTANT)
NOTHING auto-sends. All drafts are for approval. This is by design - same rule Gmail / Outlook apps use.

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
app.py - Dashboard: Urgent / Calendar / Drafts
agents/
  classifier.py
  calendar_checker.py
  reply_drafter.py
  rescheduler.py
  orchestrator.py
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
  time_utils.py - clash detection, free slot finding
tests/
  test_classifier.py
  test_calendar_checker.py
  test_reply_drafter.py
  test_orchestrator.py
data/
  sample_emails.json - 6 sample emails
  sample_calendar.json - 5 sample meetings
log.md, README.md, requirements.txt
```

 How to use

1. Use sample emails + calendar (already loaded) OR paste your own
2. Click Scan
3. See: Urgent list, Clash warnings, Draft replies
4. Copy draft / Approve - never auto-sent

 Real version upgrade
Replace data/*.json with Gmail API + Google Calendar API. Agents stay same.
