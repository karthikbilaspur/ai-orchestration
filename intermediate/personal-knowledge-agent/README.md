# 2. Personal Knowledge Agent

Upload notes / PDFs / scripts -> Ask anything -> Answer WITH citations + "Not in your docs" when missing.

 What it does

1. Ingester - Loads .txt / .md / pasted text, splits into chunks with Source labels
2. Retriever - TF-IDF keyword search + re-ranking (swap with ChromaDB later, same API)
3. Answerer - Answers ONLY from retrieved chunks. If nothing matches, says "Not in your docs" - never hallucinates
4. Chat Memory - Remembers follow-up questions in same session ("What about Arya?" = uses last topic)
5. Orchestrator - Ingest -> Retrieve -> Answer -> Citations -> Follow-up handling

 Why this is different from Agentic RAG (Project 5)?

Project 5 = agent decides IF to search + rewrites query.
This one = YOUR personal second brain. Focus is: chat + memory + strict "don't hallucinate" + multi-doc upload.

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
app.py - Streamlit chat UI + upload + history
agents/
  ingester.py - load txt/md, chunking
  retriever.py - TF-IDF search + re-rank
  answerer.py - strict answer with citations / Not in docs
  chat_memory.py - session follow-up handling
  orchestrator.py - full pipeline
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
  chunker.py
  vector_store.py
tests/
  test_ingester.py
  test_retriever.py
  test_answerer.py
  test_orchestrator.py
data/
  notes_sample.txt - sample notes (Kabir / SML / Maratha)
  scripts_sample.txt
log.md, README.md, requirements.txt
```

 How to use

1. Use sample docs (already loaded) OR paste your own / upload .txt
2. Ask: "What is Kabir's fear?" / "Who led Maratha navy?"
3. Ask follow-up: "What about Arya?" - it remembers context
4. Ask something NOT in docs: "What is quantum physics?" -> "Not in your docs"

 Notes

- DEMO_MODE=true works without API key
- Strict mode: threshold 0.3 - if best chunk scores below that, returns Not in docs
