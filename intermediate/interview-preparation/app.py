import streamlit as st, pathlib
from typing import TypedDict, cast
from agents.orchestrator import InterviewOrchestrator


class InterviewQuestion(TypedDict):
    type: str
    question: str


st.set_page_config(page_title="Interview Prep Coach", page_icon="🎤")
st.title("🎤 Interview Prep Coach")
st.caption("JD + Resume → 10 Questions → You Answer → Score + STAR Improved Version")
jd = st.text_area("Paste Job Description", value=pathlib.Path("data/sample_jd.txt").read_text(encoding="utf-8"), height=120)
resume = st.text_area("Paste Your Resume", value=pathlib.Path("data/sample_resume.txt").read_text(encoding="utf-8"), height=120)
if "orch" not in st.session_state: st.session_state.orch = InterviewOrchestrator()
if "qs" not in st.session_state: st.session_state.qs = []
if st.button("📝 Generate 10 Questions", type="primary", use_container_width=True):
    st.session_state.qs = st.session_state.orch.generate(jd, resume)
    st.session_state.idx = 0
if st.session_state.qs:
    qs = cast(list[InterviewQuestion], st.session_state.qs)
    idx = st.session_state.get("idx", 0)
    q = cast(InterviewQuestion, qs[idx])
    st.subheader(f"Q{idx+1}/{len(qs)} [{q['type']}]")
    question_text: str = str(q["question"])
    st.markdown(question_text)
    ans = st.text_area("Your answer (even rough is fine)", height=120, key=f"ans_{idx}", placeholder="Type your answer... e.g. When I wrote... I did... Result was...")
    col1, col2 = st.columns(2)
    if col1.button("✅ Evaluate My Answer", type="primary"):
        if len(ans.strip())<10: st.error("Type at least a line.")
        else:
            r = st.session_state.orch.answer_one(q, ans)
            st.session_state.last = r
            st.success(f"Score: {r['scores']['total']}/30 - Clarity {r['scores']['clarity']} | Proof {r['scores']['proof']} | Confidence {r['scores']['confidence']}")
            st.markdown(f"**Feedback:** {cast(str, r['feedback'])}")
            st.subheader("⭐ Improved STAR Version")
            st.markdown(cast(str, r["improved"]))
    if col2.button("➡️ Next Question"):
        st.session_state.idx = min(idx+1, len(qs)-1)
        st.rerun()
    if st.session_state.orch.results:
        rep = st.session_state.orch.final_report()
        st.info(f"📊 So far: Avg {rep.get('total_avg')}/30 | Weakest: {rep.get('weakest')} | Answered: {len(st.session_state.orch.results)}/10")
