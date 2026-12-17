# Multi-Agent Debate App

Topic in -> 3 agents argue different sides -> Moderator summarizes -> Judge picks strongest argument.

 What it does

1. Debater A (Pro) - Argues FOR topic. 3 points + 1 example + 1 rebuttal to opponent
2. Debater B (Con) - Argues AGAINST topic. Same structure, opposite side
3. Debater C (Neutral / Practical) - Argues "It depends" - when it works, when it doesn't, what to do in real life
4. Moderator Agent - Summarizes all 3: where they agree, where they disagree, key clash
5. Judge Agent - Scores each on Logic / Evidence / Clarity (1-10 each) -> Picks winner + why
6. Orchestrator - Debate (3 in parallel) -> Moderator -> Judge -> Final Verdict

 Why 3 sides, not 2?
Pro vs Con is a fight. Pro vs Con vs Practical gives you a decision you can actually use.

 Setup

```bash
pip install -r req.txt
cp .env.example .env
streamlit run app.py
```

 Run Tests

```bash
pytest -v
```

 Structure

app.py - Topic -> 3 Debates -> Moderator -> Judge -> Verdict
agents/
  debater.py - one class, 3 roles (Pro / Con / Practical)
  moderator.py
  judge.py
  orchestrator.py
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
  scorer.py - score parsing, winner picking
tests/
  test_debater.py
  test_moderator.py
  test_judge.py
  test_orchestrator.py
data/
  sample_topics.txt
log.md, README.md, requirements.txt

 How to use

1. Enter topic: e.g. "Should writers use AI?"
2. Click Start Debate
3. Read 3 sides, Moderator summary, Judge verdict
4. Download full debate as .md

 Notes
  
- DEMO_MODE=true works without API key
- Judge is strict: vague arguments score low on Evidence
