# Run Log - Codebase Explainer Agent

## Sample Run - 2026-12-07 21:35:10
```
[21:35:10] INFO - App started - Codebase Explainer v1.0
[21:35:10] INFO - DEMO_MODE=True
[21:35:18] INFO - Orchestrator started - path='data/sample_repo'
[21:35:18] INFO - Scanner done - files=3 lines=85
[21:35:18] INFO - Mapper done - entry=app.py imports=4
[21:35:18] INFO - Explainer done - files explained=3
[21:35:25] INFO - QA: Q='Where is login?' -> Found app.py:12 - 'def login()'
[21:35:25] INFO - QA: Q='Where is payment?' -> Not Found
```

## Test Run
```
pytest -v
4 passed
```
[00:43:43] INFO - Orchestrator started - path='data/sample_repo'
[00:43:43] INFO - Scanner done - files=3 lines=25
[00:44:43] INFO - Orchestrator started - path='data/sample_repo'
[00:44:43] INFO - Scanner done - files=3 lines=25
