# 7. News Briefing Agent

Pick 4 topics -> Search news -> Filter duplicates -> Summarizer makes 1-page brief per topic -> One digest.

## What it does
1. **Fetcher Agent** - Fetches news per topic (DEMO: sample data, Real: plug NewsAPI / Tavily / RSS)
2. **Deduper Agent** - Removes duplicate / near-duplicate stories (same title / same URL / 80% same words)
3. **Summarizer Agent** - 1-page brief per topic: Top 3 stories, Why it matters, What to watch
4. **Digest Builder** - Combines 4 topics into ONE digest with equal space per topic
5. **Orchestrator** - Fetch (parallel, 4 topics) -> Dedupe -> Summarize (parallel) -> Digest

## Why equal space?
Most briefings give 80% to first topic. This one forces 1 page per topic - you picked 4, you get 4.

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```

## Run Tests
```bash
pytest -v
```

## Structure
```
app.py - Pick topics -> Digest
agents/
  fetcher.py
  deduper.py
  summarizer.py
  digest_builder.py
  orchestrator.py
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
  similarity.py - duplicate detection (Jaccard)
tests/
  test_fetcher.py
  test_deduper.py
  test_summarizer.py
  test_orchestrator.py
data/
  sample_news.json - 12 sample stories across 4 topics
log.md, README.md, requirements.txt
```

## How to use
1. Pick / edit 4 topics (default: AI, Maratha History, Indian Cinema, Fitness)
2. Click Generate Digest
3. Get 1 page per topic + Download .md

## Real version upgrade
Replace fetcher with NewsAPI / RSS. Rest stays same.
