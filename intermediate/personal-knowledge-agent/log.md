# Run Log - Personal Knowledge Agent

## Sample Run - 2026-12-07 20:35:10
```
[20:35:10] INFO - App started - Personal Knowledge Agent v1.0
[20:35:10] INFO - DEMO_MODE=True
[20:35:10] INFO - Docs loaded - files=2 chunks=18
[20:35:18] INFO - User Q: What is Kabir's fear?
[20:35:18] INFO - Retriever: top_chunks=3 best_score=0.85
[20:35:18] INFO - Answerer: citations=2 - strict mode ON
[20:35:18] INFO - Answer: Kabir is afraid of confrontation...
[20:35:25] INFO - User Q: What about Arya?
[20:35:25] INFO - ChatMemory: resolved follow-up -> 'What about Arya? (context: Kabir)'
[20:35:25] INFO - Retriever: top_chunks=3 best_score=0.72
[20:35:30] INFO - User Q: What is quantum physics?
[20:35:30] INFO - Retriever: best_score=0.0 < threshold 0.3
[20:35:30] INFO - Answerer: NOT IN DOCS - refusing to hallucinate
[20:35:30] INFO - Orchestrator done
```

## Test Run
```
pytest -v
test_ingester.py::test_chunking PASSED
test_retriever.py::test_finds_relevant PASSED
test_answerer.py::test_not_in_docs PASSED
test_orchestrator.py::test_full_pipeline PASSED
4 passed
```
[00:20:53] INFO - Docs loaded - files=2 chunks=2
[00:22:23] INFO - Docs loaded - files=3 chunks=3
[00:22:38] INFO - User Q: what is
[00:22:38] INFO - Retriever: top_chunks=0 best_score=0
[00:22:38] INFO - Answerer: found=False
