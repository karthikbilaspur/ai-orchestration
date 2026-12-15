import streamlit as st, pathlib
from agents.orchestrator import RAGOrchestrator
from typing import Any, Callable, cast
from utils.chunker import chunk_docs as _chunk_docs  # pyright: ignore[reportUnknownVariableType]
from utils.parser import clean_question

chunk_docs: Callable[[dict[str, str]], list[Any]] = cast(Callable[[dict[str, str]], list[Any]], _chunk_docs)

st.set_page_config(page_title="Agentic RAG", page_icon="📚")
st.title("📚 Agentic RAG for Your Docs")
st.caption("Agent decides → rewrites query → retrieves → re-ranks → answers with citations")
# Load sample docs
docs: dict[str, str] = {}
for p in sorted(pathlib.Path("sample_docs").glob("*.txt")):
    docs[p.name] = p.read_text(encoding="utf-8")
st.sidebar.header("📄 Docs")
extra = st.sidebar.text_area("Add your own doc (paste text)", height=150, placeholder="Paste story bible, research, notes...")
if extra.strip():
    docs["my_doc.txt"] = extra
chunks = chunk_docs(docs)
st.sidebar.caption(f"Chunks loaded: {len(chunks)}")
for name in docs: st.sidebar.caption(f"- {name}")
q = st.text_input("Ask about your docs", value="Who led the Maratha navy?")
if st.button("🔍 Ask", type="primary"):
    q = clean_question(q)
    if len(q) < 3: st.error("Ask a question.")
    else:
        r: dict[str, Any] = cast(dict[str, Any], cast(Any, RAGOrchestrator(chunks)).run(q))
        st.markdown(r["answer"])
        if r["queries"]:
            with st.expander("🧭 Queries used (original + rewrites)"):
                for qq in r["queries"]: st.markdown(f"- {qq}")
        if r["chunks"]:
            with st.expander("📦 Chunks retrieved"):
                for c in r["chunks"]: st.markdown(f"**{c['doc']}** (score {c['score']}): {c['text'][:300]}...")
