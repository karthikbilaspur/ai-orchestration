# 9. Fitness / Habit Coach Agent

Log workout / food -> Tracks streak -> Checks plan vs actual -> Suggests harder variation -> Weekly report.

 What it does

1. Logger Agent - Logs workout (exercise, sets, reps, hold time) + food (meal, calories) with date
2. Streak Agent - Calculates current streak, longest streak, total workouts, consistency %
3. Checker Agent - Plan vs Actual: Did you do what you planned? Missing days? Over / under?
4. Progression Agent - Suggests HARDER variation when you hit target (not longer hold): e.g. Plank 90s -> Shoulder-tap plank, Wall pushup -> Knee pushup
5. Reporter Agent - Weekly report: workouts, streak, best day, weakest area, next week's plan
6. Orchestrator - Log -> Streak -> Check -> Progress -> Report

 Progression Rule (core idea)
Don't extend hold time forever. When you hit target 2 days in a row, move to harder variation.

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

```text
app.py - Log workout / food -> Dashboard -> Weekly report
agents/
  logger_agent.py
  streak_agent.py
  checker.py
  progression_agent.py
  reporter.py
  orchestrator.py
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
  progression.py - variation ladder (single source of truth)
tests/
  test_logger.py
  test_streak.py
  test_progression.py
  test_orchestrator.py
data/
  sample_logs.json - 10 days sample logs
  plan.json - weekly plan
log.md, README.md, requirements.txt
```

 How to use

1. Use sample logs OR log your own: e.g. High Plank 90s, Wall Pushup 15
2. See streak, plan vs actual
3. Get next progression: Shoulder-tap plank / Knee pushup
4. Generate weekly report

 Notes

- DEMO_MODE=true works without API key
- Logs saved to data/logs.json (created on first log)
