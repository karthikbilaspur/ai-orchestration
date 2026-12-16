import streamlit as st, pathlib
from typing import cast
from agents.orchestrator import KnowledgeOrchestrator
from utils.parser import clean_question
st.set_page_config(page_title="Personal Knowledge Agent", page_icon="🧠")
st.title("🧠 Personal Knowledge Agent")
st.caption("Your second brain - answers ONLY from your docs, with citations")
# Docs
docs: dict[str, str] = {}
for p in sorted(pathlib.Path("data").glob("*.txt")):
    docs[p.name] = p.read_text(encoding="utf-8")
st.sidebar.header("📄 Your Docs")
uploaded = st.sidebar.file_uploader("Upload .txt / .md", type=["txt", "md"], accept_multiple_files=True)
if uploaded:
    from agents.ingester import Ingester
    uploaded_docs = Ingester().load_files(uploaded)
    docs.update(uploaded_docs)
extra = st.sidebar.text_area("Or paste a doc", height=120, placeholder="Paste notes...")
if extra.strip():
    docs["pasted.txt"] = extra
st.sidebar.caption(f"Docs: {len(docs)}")
for n in docs: st.sidebar.caption(f"- {n}")
if "orch" not in st.session_state or st.session_state.get("docs_hash") != str(docs):
    st.session_state.orch = KnowledgeOrchestrator(docs)
    st.session_state.docs_hash = str(docs)
    st.session_state.history = []
history_value = cast(object, st.session_state.history)
history: list[tuple[str, str]] = []
if isinstance(history_value, list):
    for item in cast(list[object], history_value):
        if isinstance(item, tuple):
            item_tuple = cast(tuple[object, ...], item)
            if len(item_tuple) == 2:
                question, answer = item_tuple
                if isinstance(question, str) and isinstance(answer, str):
                    history.append((question, answer))
for q, a in history:
    with st.chat_message("user"):
        st.markdown(str(q))
    with st.chat_message("assistant"):
        st.markdown(str(a))
q = st.chat_input("Ask about your docs... e.g. What is Kabir's fear?")
if q:
    q = clean_question(q)
    with st.chat_message("user"):
        st.markdown(q)
    r = st.session_state.orch.run(q)
    history.append((q, r["answer"]))
    st.session_state.history = history
    with st.chat_message("assistant"):
        st.markdown(r["answer"])
        if not r["found"]:
            st.warning("Not in your docs - I refused to hallucinate ✅")
        with st.expander("📦 Chunks used"):
            for c in r["chunks"]:
                st.markdown(f"**{c['doc']}** (score {c['score']}): {c['text'][:300]}...")
st.markdown("**Try:** `What is Kabir's fear?` → then `What about Arya?` → then `What is quantum physics?` (should say Not in docs)")
