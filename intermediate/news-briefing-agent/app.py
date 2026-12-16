import streamlit as st
from agents.orchestrator import BriefingOrchestrator
st.set_page_config(page_title="News Briefing Agent", page_icon="📰")
st.title("📰 News Briefing Agent")
st.caption("Pick 4 topics → Dedupe → 1-page brief per topic → One digest, equal space")
defaults = ["AI", "Maratha History", "Indian Cinema", "Fitness"]
cols = st.columns(4)
topics: list[str] = []
for i, col in enumerate(cols):
    topic = col.text_input(f"Topic {i+1}", value=defaults[i])
    topics.append(topic)
if st.button("📰 Generate Digest", type="primary", use_container_width=True):
    with st.spinner("Fetching + deduping + summarizing..."):
        r = BriefingOrchestrator().run(topics)
    st.success(f"Done in {r['elapsed']}s - Removed {r['removed']} duplicate(s)")
    for b in r["briefs"]:
        st.markdown(b["brief"])
        st.markdown("---")
    st.download_button("⬇️ Download Digest (.md)", r["digest"], file_name="morning_briefing.md")
