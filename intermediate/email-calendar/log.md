# Run Log - Smart Email + Calendar Assistant

## Sample Run - 2026-12-07 20:55:10

```text
[20:55:10] INFO - App started - Email + Calendar Assistant v1.0
[20:55:10] INFO - DEMO_MODE=True
[20:55:10] INFO - Loaded - emails=6 meetings=5
[20:55:18] INFO - Orchestrator started
[20:55:18] INFO - Classifier: Urgent=2 Reply Needed=2 FYI=1 Spam=1
[20:55:18] INFO - CalendarChecker: meetings_today=3 clashes=1 free_slots=2
[20:55:18] INFO - Clash found: 'Team Sync 10:00-11:00' overlaps 'Client Call 10:30-11:30'
[20:55:20] INFO - ReplyDrafter: drafts=4
[20:55:20] INFO - Rescheduler: suggested new time for Client Call -> 14:00-15:00
[20:55:20] INFO - Orchestrator done - summary='2 urgent, 1 clash'
```

## Test Run

```text
pytest -v
4 passed
```

[17:16:35] INFO - Orchestrator started
[17:16:35] INFO - Classifier: {'Urgent': 1, 'Reply Needed': 2, 'FYI': 2, 'Spam': 1}
[17:16:35] INFO - CalendarChecker: clashes=1 free_slots=4
[17:16:35] INFO - ReplyDrafter: drafts=3
[17:16:35] INFO - Orchestrator done - summary='1 urgent, 2 need reply, 1 clash(es)'
