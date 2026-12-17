import streamlit as st
from agents.orchestrator import DebateOrchestrator
from utils.parser import clean_topic
st.set_page_config(page_title="Multi-Agent Debate", page_icon="⚖️")
st.title("⚖️ Multi-Agent Debate App")
st.caption("Topic → Pro vs Con vs Practical → Moderator → Judge picks strongest")
topic = st.text_input("Enter topic", value="Should writers use AI?")
st.caption("Try: Is gym necessary to get fit? • Should YouTube creators post daily? • Is remote work better than office?")
if st.button("⚡ Start Debate", type="primary", use_container_width=True):
    topic = clean_topic(topic)
    with st.spinner("Debating..."):
        r = DebateOrchestrator().run(topic)
    st.success(f"Done in {r['elapsed']}s - Winner: {r['winner']}")
    cols = st.columns(3)
    for col, role in zip(cols, ["Pro", "Con", "Practical"]):
        with col:
            st.subheader(f"{role} ({r['judged']['scored'][role]['scores']['total']}/30)")
            st.markdown(str(r["debates"][role]["argument"]))
    st.subheader("🎤 Moderator")
    st.info(r["moderator"]["summary"])
    st.subheader(f"🏆 Judge Verdict: {r['winner']} wins")
    for role, s in r["judged"]["scores"].items():
        st.markdown(f"- **{role}**: Logic {s['logic']} | Evidence {s['evidence']} | Clarity {s['clarity']} = **{s['total']}/30**")
    st.download_button("⬇️ Download Full Debate (.md)", r["transcript"], file_name="debate.md")
