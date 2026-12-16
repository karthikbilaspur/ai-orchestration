import streamlit as st
from agents.orchestrator import CodebaseOrchestrator
st.set_page_config(page_title="Codebase Explainer", page_icon="💻")
st.title("💻 Codebase Explainer Agent")
st.caption("Scan → Map → Explain → Ask 'Where is login?' with file + line")
path = st.text_input("Repo folder path", value="data/sample_repo")
if st.button("🔍 Scan Repo", type="primary", use_container_width=True):
    r = CodebaseOrchestrator().run(path)
    st.session_state.r = r
    st.session_state.orch = CodebaseOrchestrator()
    st.session_state.orch.scanned = r["scanned"]
    st.success(f"Scanned {r['scanned']['file_count']} files, {r['scanned']['total_lines']} lines in {r['elapsed']}s")
if "r" in st.session_state:
    r = st.session_state.r
    st.subheader("🗺️ Architecture")
    st.markdown(str(r["mapped"]["architecture"]))
    st.markdown(str(r["explained"]["summary"]))
    st.subheader("📄 Files")
    for e in r["explained"]["explanations"]:
        st.markdown(f"**{e['file']}** - {e['explanation']}")
    st.subheader("❓ Ask About Code")
    q = st.text_input("Ask", value="Where is login?", key="q")
    if st.button("Ask"):
        ans = st.session_state.orch.ask(q)
        if ans["found"]: st.success(ans["answer"])
        else: st.warning(ans["answer"])
    st.caption("Try: Where is logout? / Where is helper? / Where is payment? (should say Not Found)")
