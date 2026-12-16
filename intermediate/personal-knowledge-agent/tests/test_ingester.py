from agents.ingester import Ingester
def test_chunking():
    docs = {"a.txt": "hello world " * 200}
    chunks = Ingester().run(docs)
    assert len(chunks) > 1
    assert chunks[0]["doc"] == "a.txt"
