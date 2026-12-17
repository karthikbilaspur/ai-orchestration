import streamlit as st, json, pathlib
from agents.orchestrator import FitnessOrchestrator
st.set_page_config(page_title="Fitness / Habit Coach", page_icon="💪")
st.title("💪 Fitness / Habit Coach Agent")
st.caption("Log → Streak → Plan vs Actual → Harder Variation (not longer hold) → Weekly Report")
logs = json.loads(pathlib.Path("data/sample_logs.json").read_text(encoding="utf-8"))
plan = json.loads(pathlib.Path("data/plan.json").read_text(encoding="utf-8"))
if "orch" not in st.session_state: st.session_state.orch = FitnessOrchestrator(logs, plan)
with st.expander("➕ Log Workout / Food"):
    col1, col2, col3 = st.columns(3)
    ex = col1.selectbox("Exercise / Meal", ["High Plank", "Wall Pushup", "Squat", "Lunch", "Dinner"])
    val = col2.number_input("Value (sec / reps / kcal)", value=90)
    unit = col3.selectbox("Unit", ["sec", "reps", "kcal"])
    date = st.date_input("Date")
    if st.button("Log It"):
        typ = "food" if unit=="kcal" else "workout"
        st.session_state.orch.add_log({"date": str(date), "type": typ, "exercise": ex, "value": val, "unit": unit})
        st.success("Logged ✅")
if st.button("📊 Generate Report", type="primary", use_container_width=True):
    r = st.session_state.orch.run()
    col1, col2, col3 = st.columns(3)
    col1.metric("Current Streak", f"{r['streak']['current']} days")
    col2.metric("Longest", f"{r['streak']['longest']} days")
    col3.metric("Consistency", f"{r['streak']['consistency']}%")
    st.info(r["check"]["message"])
    st.subheader("⬆️ Progression")
    for p in r["progress"]:
        if p["upgrade"]: st.success(f"{p['exercise']} → {p['next']} - {p['reason']}")
        else: st.text(f"{p['exercise']} → Stay - {p['reason']}")
    st.markdown(r["report"])
    st.download_button("⬇️ Download Weekly Report (.md)", r["report"], file_name="weekly_report.md")
