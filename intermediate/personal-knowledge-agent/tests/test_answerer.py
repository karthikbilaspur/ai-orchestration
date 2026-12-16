from agents.answerer import Answerer, Chunk
def test_not_in_docs():
    out = Answerer().run("What is quantum physics?", [])
    assert out["found"] is False and "Not in your docs" in out["answer"]
def test_answers_from_chunks():
    chunks: list[Chunk] = [{"doc": "a.txt", "chunk_id": 1, "text": "Kabir is afraid of confrontation", "score": 0.9}]
    out = Answerer().run("What is Kabir afraid of?", chunks)
    assert out["found"] is True and "Source 1" in out["answer"]
