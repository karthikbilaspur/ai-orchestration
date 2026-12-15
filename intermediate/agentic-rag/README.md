# Agentic RAG for Your Own Docs

Upload PDFs / paste docs -> Agent decides WHEN to search, rewrites query, re-ranks, answers WITH citations.

 Why Agentic RAG (not plain RAG)?
Plain RAG: always retrieves, even when question is simple.
Agentic RAG: Agent decides:

1. Do I need to search? (Yes / No)
2. What query to use? (Rewrite + multi-query)
3. Are results good enough? (If no, retry with new query)
4. Answer with citations from retrieved chunks only.

 Setup

```bash
pip install -r requirements.txt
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
  retriever.py - chunking + keyword retrieval + re-ranking
  rewriter.py - query rewriting + multi-query
  answerer.py - answers ONLY from retrieved chunks + citations
  orchestrator.py - Decide -> Rewrite -> Retrieve -> Re-rank -> Answer -> Retry if weak
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
  chunker.py
tests/
  test_chunker.py
  test_retriever.py
  test_rewriter.py
  test_orchestrator.py
log.txt, requirements.txt, README.md
sample_docs/
  maratha_navy.txt
  story_bible.txt
```

 How to use

1. Paste docs OR use sample docs (already loaded)
2. Ask: "Who led the Maratha navy?" / "What is Kabir's backstory?"
3. Get answer + [Source 1] citations + chunks used

 Real version upgrade
Replace retriever.py keyword search with ChromaDB + embeddings (sentence-transformers).
Everything else stays same.
