import streamlit as st
from agents.orchestrator import AssistantOrchestrator
st.set_page_config(page_title="Tool-Using Assistant", page_icon="🤖")
st.title("🤖 Tool-Using Personal Assistant")
st.caption("It actually CALLS tools: weather • search • notes • calculator")
if "history" not in st.session_state: st.session_state.history = []
if "assistant" not in st.session_state: st.session_state.assistant = AssistantOrchestrator()
st.markdown("**Try:** `Weather in Mumbai` • `Search for Maratha navy` • `Save a note: cyber wrestling arena` • `List my notes` • `What is 45 * 12 + 30?`")
for role, text in st.session_state.history:
    with st.chat_message(role): st.write(text)
msg = st.chat_input("Ask me something...")
if msg:
    st.session_state.history.append(("user", msg))
    with st.chat_message("user"): st.write(msg)
    result = st.session_state.assistant.run(msg)
    st.session_state.history.append(("assistant", result["reply"]))
    with st.chat_message("assistant"):
        st.write(result["reply"])
        if result["tool_calls"]:
            with st.expander("🔧 Tools called"):
                st.json(result["tool_calls"])
