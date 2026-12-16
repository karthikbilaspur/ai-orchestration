# Codebase Explainer Agent

Paste GitHub repo / folder -> Maps files -> Explains architecture -> Answers "Where is login?" with file + line.

 What it does

1. Scanner Agent - Walks folder, lists .py / .js / .md files, counts lines, ignores __pycache__ / .git / venv
2. Mapper Agent - Builds architecture map: Entry point -> Agents -> Utils -> Tests -> Data. Shows imports between files.
3. Explainer Agent - Explains each file in 2 lines + whole repo in 1 para (what it does, how to run it)
4. QA Agent - Answers questions with file + line citations: "Where is login?" -> `app.py:42` + code snippet. If not found, says Not Found.
5. Orchestrator - Scan -> Map -> Explain -> QA ready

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
app.py - Upload folder path / paste code -> Map + Explain + Ask
agents/
  scanner.py
  mapper.py
  explainer.py
  qa_agent.py
  orchestrator.py
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
  code_parser.py - imports, functions, classes extraction
tests/
  test_scanner.py
  test_mapper.py
  test_qa_agent.py
  test_orchestrator.py
data/
  sample_repo/ - tiny sample repo to test with
log.md, README.md, requirements.txt
```

 How to use

1. Use sample repo (already loaded) OR paste your repo path
2. Click Scan
3. See: File map + Architecture + File explanations
4. Ask: "Where is login?" / "Where is orchestrator?" / "How to run?"

 Notes

- DEMO_MODE=true works without API key
- Works on any folder: .py, .js, .ts, .md
