import streamlit as st
from agents.orchestrator import ScriptFeedbackOrchestrator
from utils.parser import clean_script, word_count

st.set_page_config(page_title="Script Feedback Pipeline", page_icon="🎬")
st.title("🎬 Script Feedback Pipeline")
st.caption("Summarizer → Critic → Fixer — in one click")

sample = """INT. COFFEE SHOP - NIGHT
ARYA stares at her phone. A message: 'Don't come home.'
KABIR enters, soaked. He sits without asking.
KABIR: You got it too?
ARYA: (beat) Who sent it?"""

script = st.text_area("Paste your scene / script", value=sample, height=260)
focus = st.selectbox("Focus", ["All", "Structure", "Dialogue", "Pacing", "Stakes"])
col1, col2 = st.columns(2)
with col1:
    st.metric("Words", word_count(script))
with col2:
    run = st.button("🚀 Run Feedback", type="primary", use_container_width=True)

if run:
    if len(clean_script(script)) < 20:
        st.error("Paste at least 20 characters.")
    else:
        with st.spinner("Running agents... Summarizer → Critic → Fixer"):
            result = ScriptFeedbackOrchestrator().run(clean_script(script), focus)
        st.success(f"Done in {result['elapsed']}s")
        st.subheader("📋 Summary")
        summary_text: str = str(result["summary"]["raw"])
        st.markdown(summary_text)
        st.subheader("⭐ Scores")
        st.json(result["critic"]["scores"])
        st.subheader("🕵️ Critic Notes")
        critic_text: str = str(result["critic"]["raw"])
        st.markdown(critic_text)
        st.subheader("🛠️ Suggested Fixes")
        fixer_text: str = str(result["fixer"]["raw"])
        st.markdown(fixer_text)
        st.download_button("⬇️ Download Final Notes (.md)", result["final_notes"], file_name="final_notes.md")
