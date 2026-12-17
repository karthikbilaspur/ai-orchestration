# 5. Interview Prep Coach

Paste Job Description + Your Resume -> Question Generator -> You answer -> Evaluator scores -> Gives better version. Loop for 10 questions.

 What it does

1. Question Generator Agent - Generates 10 questions: 4 Technical / 3 Behavioural / 3 Situational, tailored to JD + Resume (not generic)
2. Evaluator Agent - Scores YOUR answer: Clarity (1-10) / Proof (1-10) / Confidence (1-10) + what was missing
3. Improver Agent - Rewrites your answer using STAR (Situation-Task-Action-Result) keeping YOUR facts
4. Orchestrator - Generate questions -> Loop: Answer -> Evaluate -> Improve -> Next -> Final Report (average scores + weakest area)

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
app.py - Step UI: JD+Resume -> Questions -> Answer -> Score -> Improved
agents/
  question_generator.py
  evaluator.py
  improver.py
  orchestrator.py
  llm_client.py
  prompts.py
utils/
  logger.py
  parser.py
  scorer.py - STAR check, score parsing, average
tests/
  test_question_generator.py
  test_evaluator.py
  test_improver.py
  test_orchestrator.py
data/
  sample_jd.txt
  sample_resume.txt
log.md, README.md, requirements.txt
```

 How to use

1. Paste JD + Resume (or use samples)
2. Generate 10 questions
3. Pick Q1, type your answer (even rough)
4. Get score + improved STAR version
5. Repeat -> Final report shows weakest area to practice

 Notes

- DEMO_MODE=true works without API key
- Evaluator is strict: vague answers ("I did stuff") score low on Proof
