from agents.retriever import Chunk, Retriever
CHUNKS: list[Chunk] = [{"doc":"a.txt","chunk_id":1,"text":"Kanhoji Angre led the Maratha navy"},{"doc":"a.txt","chunk_id":2,"text":"Mumbai weather is humid"}]
def test_retrieves_relevant():
    r = Retriever(CHUNKS).retrieve("Who led Maratha navy?", top_k=1)
    assert len(r)==1 and r[0]["chunk_id"]==1
def test_multi_fusion():
    r = Retriever(CHUNKS).retrieve_multi(["Maratha navy leader","Kanhoji Angre"], top_k=2)
    assert len(r)>=1
