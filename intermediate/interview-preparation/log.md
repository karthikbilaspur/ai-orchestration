# Run Log - Interview Prep Coach

## Sample Run - 2026-12-07 21:05:10

```text

[21:05:10] INFO - App started - Interview Prep Coach v1.0
[21:05:10] INFO - DEMO_MODE=True
[21:05:18] INFO - Orchestrator started - JD len=420 Resume len=380
[21:05:20] INFO - QuestionGenerator done - questions=10 (Tech=4 Behavioural=3 Situational=3)
[21:05:30] INFO - User answered Q1 - len=180 chars
[21:05:32] INFO - Evaluator done - Clarity=7 Proof=5 Confidence=6 Total=18/30
[21:05:32] INFO - Improver done - STAR version ready
[21:05:45] INFO - User answered Q2 - len=320 chars
[21:05:47] INFO - Evaluator done - Clarity=8 Proof=8 Confidence=7 Total=23/30
[21:05:47] INFO - Final Report - avg=20.5/30 weakest=Proof
```

## Test Run

```text
pytest -v
4 passed
```

[23:54:41] INFO - QuestionGenerator done - questions=10
[23:55:49] INFO - User answered Q1 - len=23
[23:55:49] INFO - Evaluator done - Total=6/30
[23:55:49] INFO - Final Report - avg=6.0 weakest=clarity
[23:57:17] INFO - Final Report - avg=6.0 weakest=clarity
