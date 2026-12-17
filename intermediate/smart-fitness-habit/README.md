# Fitness & Habit Coach — Version 3 (Intermediate)

A modest upgrade of the original Fitness Habit Coach projects. It keeps the agent-based Python structure and JSON data files while adding persistent logging, additional entry types, improved streak/progression logic, and downloadable Markdown reports.

## Features

- Log workouts, food/calories, water, sleep and habit completions.
- Persist entries in `data/logs.json` (not just Streamlit session state).
- Track workout streaks, workout counts and basic plan matching.
- Exercise progression suggestions based on target achievement on consecutive days.
- Overview metrics and recent activity in a Streamlit dashboard.
- Generate and download **daily, weekly, monthly and quarterly Markdown (`.md`) reports**.
- Save generated reports under `md-report/`.
- Plain-text application log in `log.txt`.
- Automated tests for logging, streaks, progression and reports.
- Demo-first operation; no API key required.

## Requirements

Python 3.10 or newer is recommended.

## Setup

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r req.txt
```

## Run the app

```bash
streamlit run app.py
```

## Run tests

```bash
pytest -q
```

## Project structure

```text
fitness-habit-v3/
├── app.py
├── agents/
│   ├── checker.py
│   ├── logger_agent.py
│   ├── orchestrator.py
│   ├── progression_agent.py
│   ├── reporter.py
│   ├── streak_agent.py
│   ├── llm_client.py
│   └── prompts.py
├── data/
│   ├── logs.json
│   ├── plan.json
│   └── habits.json
├── md-report/
├── tests/
├── utils/
│   ├── logger.py
│   ├── parser.py
│   ├── progression.py
│   ├── reports.py
│   └── storage.py
├── log.txt
├── req.txt
└── README.md
```

## Report periods

- **Daily:** selected calendar date.
- **Weekly:** Monday through Sunday containing the selected date.
- **Monthly:** first through last day of the selected month.
- **Quarterly:** calendar quarter (Jan–Mar, Apr–Jun, Jul–Sep, Oct–Dec).

The report download button creates a Markdown file. The save button also writes a copy to `md-report/`.

## Data and privacy

All logs are stored locally in JSON files in the project folder. Back up `data/` regularly. This is a personal-use starter project, not a medical device or a substitute for professional guidance. Calorie, water and sleep summaries are based only on values entered by the user.

## Notes

The plan checker is intentionally simple and matches configured exercise types/days. It is not a full calendar scheduler. The optional `LLMClient` is a demo placeholder; the application does not require external AI services.
