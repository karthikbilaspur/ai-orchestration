from utils.chunker import chunk_text, chunk_docs
def test_chunker_splits():
    chunks = chunk_text("word " * 1000, chunk_size=100, overlap=10)
    assert len(chunks) > 5
    assert all("text" in c for c in chunks)
def test_chunk_docs():
    out = chunk_docs({"a.txt": "hello world " * 100})
    assert len(out) > 0 and out[0]["doc"] == "a.txt"
