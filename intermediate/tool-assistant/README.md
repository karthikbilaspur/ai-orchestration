# Tool-Using Personal Assistant

Chat agent that actually CALLS tools - not just pretends to.

 Tools

1. get_weather(city) - Real weather via OpenWeather (mock in DEMO mode)
2. web_search(query) - Mock search (plug Tavily/Google in real mode)
3. save_note(title, content) - Saves to notes.json
4. list_notes() - Lists saved notes
5. calculator(expression) - Safe eval for math

 How orchestration works
User message -> Router Agent decides which tool(s) to call -> Tool Executor runs them -> Responder Agent turns tool output into natural reply.
Supports parallel tools + multi-step: e.g. "Weather in Mumbai and save it as note" = weather + save_note.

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
app.py - Streamlit chat UI
agents/
  router.py - decides tools from user message (keyword + LLM)
  responder.py - turns tool results into reply
  orchestrator.py - Router -> Tools -> Responder
  llm_client.py
  prompts.py
tools/
  weather.py
  search.py
  notes.py
  calculator.py
utils/
  logger.py
tests/
  test_router.py
  test_tools.py
  test_orchestrator.py
  test_notes.py
log.txt, requirements.txt, README.md
notes.json - created on first save
```

 Try these prompts

- "Weather in Mumbai"
- "Search for Maratha navy"
- "Save a note: idea - cyber wrestling arena"
- "List my notes"
- "What is 45 * 12 + 30?"
- "Weather in Bengaluru and save it as note"
