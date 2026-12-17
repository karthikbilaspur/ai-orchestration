from agents.question_generator import QuestionGenerator
def test_10_questions():
    qs = QuestionGenerator().run("JD writer", "Resume writer")
    assert len(qs)==10
    types = [q["type"] for q in qs]
    assert "Technical" in types and "Behavioural" in types
