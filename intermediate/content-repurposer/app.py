import streamlit as st
from agents.orchestrator import RepurposeOrchestrator
from utils.parser import word_count
st.set_page_config(page_title="Content Repurposer", page_icon="🔁")
st.title("🔁 Multi-Agent Content Repurposer")
st.caption("1 input → Tweet Thread + YouTube Outline + Instagram Caption — in parallel")
sample = """Most writers fail not because they lack talent, but because they never finish. They rewrite the first chapter 20 times. The fix is simple: finish a bad draft first, then fix it. A finished bad draft beats a perfect unfinished one every time."""
text = st.text_area("Paste long text (blog / script / notes)", value=sample, height=220)
st.metric("Words", word_count(text))
if st.button("🚀 Repurpose", type="primary", use_container_width=True):
    if len(text.strip()) < 50:
        st.error("Paste at least 50 characters.")
    else:
        with st.spinner("3 agents working in parallel..."):
            r = RepurposeOrchestrator().run(text)
        st.success(f"Done in {r['elapsed']}s")
        tab1, tab2, tab3 = st.tabs(["🐦 Tweet Thread", "🎥 YouTube", "📸 Instagram"])
        with tab1: st.markdown(str(r["tweet"]["raw"]), unsafe_allow_html=False)
        with tab2: st.markdown(str(r["youtube"]["raw"]), unsafe_allow_html=False)
        with tab3: st.markdown(str(r["instagram"]["raw"]), unsafe_allow_html=False)
        st.download_button("⬇️ Download All (.md)", r["combined"], file_name="repurposed.md")
