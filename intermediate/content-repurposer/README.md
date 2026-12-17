# Multi-Agent Content Repurposer

1 long text in -> 3 agents in parallel -> Tweet Thread + YouTube Outline + Instagram Caption

 What it does

1. Tweet Agent - Makes 5-7 tweet thread, hook first, punchy, no hashtags spam
2. YouTube Agent - Makes title + hook + 3-4 section outline + CTA
3. Instagram Agent - Makes caption + 5 hashtags + first-line hook
4. Orchestrator - Runs all 3 in PARALLEL (ThreadPool), merges results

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
app.py
agents/
  tweet_agent.py
  youtube_agent.py
  instagram_agent.py
  orchestrator.py
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
tests/
  test_tweet_agent.py
  test_youtube_agent.py
  test_instagram_agent.py
  test_orchestrator.py
log.txt, requirements.txt, README.md
```

 How to use

1. Paste blog / script / long text (200-3000 words)
2. Click Repurpose
3. Copy each output separately
4. Download all as .md
