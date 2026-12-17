from datetime import date
from typing import Any, cast

import streamlit as st
from agents.orchestrator import FitnessOrchestrator
from utils.storage import load_json, save_json
from utils.reports import build_report, period_bounds, save_report

ROOT_DATA = "data"
st.set_page_config(page_title="Fitness & Habit Coach", page_icon="💪", layout="wide")
st.title("💪 Smart Fitness Habit")
st.caption("An intermediate habit and fitness tracker with saved logs, progress summaries and Markdown reports.")

logs = load_json(f"{ROOT_DATA}/logs.json", [])
plan: dict[str, Any] = load_json(f"{ROOT_DATA}/plan.json", {"weekly_plan": []})
habits = load_json(f"{ROOT_DATA}/habits.json", ["Workout", "Drink water", "Stretch"])
orch = FitnessOrchestrator(logs, plan)

with st.sidebar:
    st.header("Add an entry")
    entry_type = st.selectbox("Entry type", ["Workout", "Food", "Water", "Sleep", "Habit"])
    entry_date = st.date_input("Date", value=date.today())
    with st.form("entry_form", clear_on_submit=True):
        if entry_type == "Workout":
            name = st.selectbox("Exercise", ["High Plank", "Wall Pushup", "Squat", "Walking", "Cycling", "Other"])
            if name == "Other":
                name = st.text_input("Exercise name")
            value = st.number_input("Amount", min_value=0.0, value=10.0, step=1.0)
            unit = st.selectbox("Unit", ["reps", "sec", "min", "km", "sets"])
            notes = st.text_input("Notes (optional)")
        elif entry_type == "Food":
            name = st.text_input("Meal / food", placeholder="e.g. Lunch")
            value = st.number_input("Calories (kcal)", min_value=0, value=400, step=25)
            unit, notes = "kcal", st.text_input("Notes (optional)")
        elif entry_type == "Water":
            name = "Water"
            value = st.number_input("Water amount (ml)", min_value=0, value=250, step=50)
            unit, notes = "ml", ""
        elif entry_type == "Sleep":
            name = "Sleep"
            value = st.number_input("Sleep duration (hours)", min_value=0.0, max_value=24.0, value=7.0, step=0.5)
            unit, notes = "hours", ""
        else:
            name = st.selectbox("Habit", habits)
            value, unit, notes = 1, "completed", st.text_input("Notes (optional)")
        submitted = st.form_submit_button("Save entry", use_container_width=True)
        if submitted:
            try:
                orch.add_log({"date": str(entry_date), "type": entry_type.lower(), "exercise": name, "value": value, "unit": unit, "notes": notes})
                save_json(f"{ROOT_DATA}/logs.json", orch.logger_agent.logs)
                st.success("Entry saved to data/logs.json")
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))

st.subheader("Overview")
today = date.today().isoformat()
today_logs = [x for x in logs if x.get("date") == today]
workouts = [x for x in logs if x.get("type") == "workout"]
food_today = sum(float(x.get("value", 0)) for x in today_logs if x.get("type") == "food")
water_today = sum(float(x.get("value", 0)) for x in today_logs if x.get("type") == "water")
sleep_today = sum(float(x.get("value", 0)) for x in today_logs if x.get("type") == "sleep")
summary = orch.run()
a, b, c, d = st.columns(4)
a.metric("Workout entries", len(workouts))
b.metric("Current streak", f"{summary['streak']['current']} days")
c.metric("Today's calories", f"{food_today:.0f} kcal")
d.metric("Today's water", f"{water_today:.0f} ml")
st.caption(f"Today's sleep logged: {sleep_today:g} hours · Total saved entries: {len(logs)}")

left, right = st.columns(2)

with left:
    st.subheader("Plan check")
    st.info(str(summary["check"]["message"]))

    if summary["check"]["missed"]:
        missed_names = [
            f"{item['day']}: {item['exercise']}"
            if isinstance(item, dict)
            else str(item)
            for item in summary["check"]["missed"]
        ]

        st.warning(
            "Planned exercises not yet recorded: "
            + ", ".join(missed_names)
        )
    else:
        st.success("All planned exercise types have been recorded.")

with right:
    st.subheader("Next exercise steps")
    for item in summary["progress"]:
        st.markdown(f"**{item['exercise']}** → {item['next']} — {item['reason']}")

st.subheader("Recent activity")
if logs:
    import pandas as pd

    recent_logs = sorted(logs, key=lambda x: x.get("date", ""), reverse=True)[:12]
    dataframe: Any = getattr(st, "dataframe")
    dataframe(cast(Any, pd.DataFrame(recent_logs)), use_container_width=True, hide_index=True)
else:
    st.info("No entries yet. Add your first entry from the sidebar.")

st.divider()
st.header("Markdown reports")
st.markdown("Choose a date, then download any report type directly as a `.md` file. Each report is also saved in `md-report/` when you click its save button.")
report_date = st.date_input("Report date / period anchor", value=date.today(), key="report_date")
report_specs = [
    ("Daily", "daily"),
    ("Weekly", "weekly"),
    ("Monthly", "monthly"),
    ("Quarterly", "quarterly"),
]
report_cols = st.columns(4)
for col, (label, key) in zip(report_cols, report_specs):
    start, end = period_bounds(key, cast(date, report_date))
    report_text = build_report(logs, plan, key, start, end)
    filename = f"{key}_report_{start.isoformat()}_{end.isoformat()}.md"
    with col:
        st.markdown(f"**{label}**")
        st.caption(f"{start:%d %b} – {end:%d %b %Y}")
        st.download_button(f"⬇️ Download {label}", data=report_text, file_name=filename,
                           mime="text/markdown", key=f"download_{key}", use_container_width=True)
        if st.button(f"Save {label}", key=f"save_{key}", use_container_width=True):
            path = save_report(report_text, filename)
            st.success(f"Saved {path}")

with st.expander("Manage your weekly plan"):
    st.caption("Edit `data/plan.json` to customize planned exercise days and targets.")
    st.json(plan)
