# Script Feedback Pipeline

Paste a scene / script -> Summarizer -> Critic -> Fixer -> Final Notes.

1. Summarizer Agent - Extracts premise, characters, beats, conflict.
2. Critic Agent - Scores Structure / Dialogue / Pacing / Stakes (1-10) + gives specific issues with line references.
3. Fixer Agent - Rewrites only the weakest parts, does NOT rewrite whole script.
4. Orchestrator - Runs them in sequence, handles retries, logs everything.

 Setup (5 mins)

```bash
pip install -r req.txt
cp .env.example .env
# put your OPENAI_API_KEY in .env
streamlit run app.py
```

 Run Tests

```bash
pytest -v
```

 Project Structure

```text
app.py - Streamlit UI
agents/
  summarizer.py
  critic.py
  fixer.py
  orchestrator.py
  prompts.py
  llm_client.py
utils/
  logger.py
  parser.py
tests/
  test_agents.py
  test_orchestrator.py
  test_parser.py
log.txt - sample run log
```

 How to use

1. Paste scene (500-3000 words works best)
2. Choose focus: Structure / Dialogue / Pacing / All
3. Click Run Feedback
4. Download final notes as .md

 Notes

- Works without API key in DEMO mode (uses mock responses) - set DEMO_MODE=true in .env
- Keep scenes under ~4000 words for best results.
