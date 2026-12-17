import streamlit as st
from agents.orchestrator import ResearchOrchestrator
from utils.parser import clean_topic, count_sources

st.set_page_config(page_title="Research Agent for Writers", page_icon="📚")
st.title("📚 Research Agent for Writers")
st.caption("Topic → Planner → Parallel Search → 1-Page Brief")

sample = "Maratha navy"
topic = st.text_input("Enter topic", value=sample)
run = st.button("🔍 Research", type="primary", use_container_width=True)

if run:
    topic = clean_topic(topic)
    if len(topic) < 3:
        st.error("Enter a topic (at least 3 characters).")
    else:
        with st.spinner("Planning → Searching in parallel → Synthesizing..."):
            result = ResearchOrchestrator().run(topic)
        st.success(f"Done in {result['elapsed']}s • {count_sources(result['search_results'])} sources")
        st.subheader("🧭 Research Queries")
        for q in result["queries"]:
            st.markdown(f"- {q}")
        st.subheader("📄 Writer Brief")
        st.markdown(result["brief"]["raw"])
        st.subheader("🔗 Sources")
        for q, items in result["search_results"].items():
            with st.expander(q):
                for it in items:
                    st.markdown(f"**{it['title']}** — {it['snippet']}")
                    st.caption(it["url"])
        st.download_button("⬇️ Download Brief (.md)", result["brief"]["raw"], file_name="brief.md")
