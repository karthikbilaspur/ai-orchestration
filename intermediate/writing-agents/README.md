# Research Agent for Writers

Topic in -> Planner splits into 4 queries -> Parallel Search -> Synthesizer merges into 1-page brief.

## What it does
1. **Planner Agent** - Breaks topic into 4 sub-queries (history, people, conflict, visual details)
2. **Searcher** - Runs queries in parallel (mock search in DEMO mode, Tavily/Google in real mode)
3. **Synthesizer Agent** - Merges results into a 1-page writer's brief with facts + story hooks + what NOT to get wrong

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env
# put your OPENAI_API_KEY in .env
streamlit run app.py
```

## Run Tests
```bash
pytest -v
```

## Structure
```
app.py - Streamlit UI
agents/
  planner.py
  searcher.py
  synthesizer.py
  orchestrator.py
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
tests/
  test_planner.py
  test_searcher.py
  test_synthesizer.py
  test_orchestrator.py
log.txt
requirements.txt
README.md
```

## How to use
1. Enter topic e.g. "Maratha navy" or "Mumbai chawl in 1980s"
2. Click Research
3. Get 1-page brief + sources + story hooks
4. Download as .md

## Notes
- DEMO_MODE=true works without API key (mock search + mock LLM)
- In real mode, plug Tavily API in searcher.py
