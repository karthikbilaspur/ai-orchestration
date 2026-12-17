import streamlit as st, json, pathlib
from agents.orchestrator import EmailCalendarOrchestrator
st.set_page_config(page_title="Smart Email + Calendar", page_icon="📧")
st.title("📧 Smart Email + Calendar Assistant")
st.caption("Scan → Urgent + Clashes → Drafts. NOTHING auto-sends - you approve.")
emails = json.loads(pathlib.Path("data/sample_emails.json").read_text(encoding="utf-8"))
meetings = json.loads(pathlib.Path("data/sample_calendar.json").read_text(encoding="utf-8"))
if st.button("🔍 Scan Emails + Calendar", type="primary", use_container_width=True):
    r = EmailCalendarOrchestrator().run(emails, meetings)
    st.success(f"✅ {r['summary']} in {r['elapsed']}s")
    st.subheader("🚨 Urgent")
    for e in [x for x in r["classified"] if x["category"]=="Urgent"]:
        st.markdown(f"**{e['subject']}** - {e['from']} - {e['reason']}")
    st.subheader("📅 Calendar - 2026-12-08")
    for m in r["calendar"]["meetings_today"]:
        st.markdown(f"- {m['start']}-{m['end']} {m['title']}")
    if r["calendar"]["clashes"]:
        st.subheader("⚠️ Clashes")
        for c in r["calendar"]["clashes"]: st.warning(c["message"])
        st.subheader("🔄 Reschedule Suggestions")
        for s in r["reschedules"]:
            st.text(s["suggestion"])
    else:
        st.success("No clashes ✅")
    st.subheader("✍️ Draft Replies (Approve Before Sending)")
    for d in r["drafts"]:
        with st.expander(f"Reply to: {d['subject']} [{d['category']}]"):
            st.text(str(d["draft"]))
            st.caption("⚠️ This is a DRAFT. Copy / edit before sending. App never auto-sends.")
    st.subheader("📊 All Emails")
    for e in r["classified"]:
        st.markdown(f"**[{str(e['category'])}]** {str(e['subject'])} - {str(e['reason'])}")
