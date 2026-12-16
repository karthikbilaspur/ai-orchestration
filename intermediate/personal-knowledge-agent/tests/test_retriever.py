from agents.ingester import Ingester
from agents.retriever import Retriever
def test_finds_relevant():
    chunks = Ingester().run({"a.txt": "Kabir is afraid of confrontation but loyal. " * 5, "b.txt": "Mumbai weather is humid. " * 5})
    hits = Retriever(chunks).retrieve("What is Kabir afraid of?")
    assert len(hits) >= 1 and "Kabir" in hits[0]["text"]
