# Run Log - News Briefing Agent

## Sample Run - 2026-12-07 21:25:10
```
[21:25:10] INFO - App started - News Briefing v1.0
[21:25:10] INFO - DEMO_MODE=True - topics=4
[21:25:18] INFO - Orchestrator started
[21:25:18] INFO - Fetcher started - 4 topics in parallel
[21:25:20] INFO - Fetcher done - total_stories=12
[21:25:20] INFO - Deduper: removed 2 duplicates - unique=10
[21:25:20] INFO - Summarizer: briefs=4 (1 per topic)
[21:25:22] INFO - DigestBuilder done - digest_len=1800 words
[21:25:22] INFO - Orchestrator done
```

## Test Run
```
pytest -v
4 passed
```
[01:03:56] INFO - Orchestrator started - topics=['AI', 'Maratha History', 'Indian Cinema', 'Fitness']
[01:03:56] INFO - Fetcher done - total_stories=9
[01:03:56] INFO - Deduper: removed 1
[01:03:56] INFO - Summarizer: briefs=4
[01:04:12] INFO - Orchestrator started - topics=['AI', 'Maratha History', 'Indian Cinema', 'Fitness']
[01:04:12] INFO - Fetcher done - total_stories=9
[01:04:12] INFO - Deduper: removed 1
[01:04:12] INFO - Summarizer: briefs=4
[01:04:55] INFO - Orchestrator started - topics=['AI', 'Maratha History', 'Indian Cinema', 'Fitness']
[01:04:55] INFO - Fetcher done - total_stories=9
[01:04:55] INFO - Deduper: removed 1
[01:04:55] INFO - Summarizer: briefs=4
