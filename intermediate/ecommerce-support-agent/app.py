import streamlit as st, json, pathlib
from typing import Any
from agents.orchestrator import SupportOrchestrator
st.set_page_config(page_title="E-commerce Support", page_icon="🛒")
st.title("🛒 E-commerce Support Agent")
st.caption("Message → Intent → Policy → Sentiment → Escalate if >₹1000 or Angry / Else Draft")
policy = pathlib.Path("data/policy.txt").read_text(encoding="utf-8")
samples = json.loads(pathlib.Path("data/sample_messages.json").read_text(encoding="utf-8"))
with st.expander("📜 Policy (editable)"):
    st.text(policy)
choice = st.selectbox("Choose sample", [f"{s['id']} - {s['customer']}: {s['message'][:60]}" for s in samples] + ["Custom..."])
if choice == "Custom...":
    msg = st.text_area("Customer message", value="I want refund of 2000, product broken, very angry")
    amount = st.number_input("Refund amount ₹", value=2000)
    days = st.number_input("Days since delivery", value=2)
    has_bill = st.checkbox("Has bill?", value=True)
    order: dict[str, Any] = {"customer": "Custom", "message": msg, "amount": amount, "days_since_delivery": days, "has_bill": has_bill}
else:
    order = samples[[f"{s['id']} - {s['customer']}: {s['message'][:60]}" for s in samples].index(choice)]
    st.markdown(f"**Customer:** {order['customer']} | **Amount:** ₹{order['amount']} | **Days:** {order['days_since_delivery']} | **Bill:** {order['has_bill']}")
    st.markdown(f"**Message:** {order['message']}")
if st.button("⚡ Process", type="primary", use_container_width=True):
    r = SupportOrchestrator(policy_text=policy).run(order)
    if r["escalate"]: st.error(f"🚨 ESCALATE TO HUMAN - {'; '.join(r['escalate_reasons'])}")
    else: st.success(f"✅ {r['verdict']}")
    col1, col2, col3 = st.columns(3)
    col1.metric("Intent", r["intent"]["intent"])
    col2.metric("Policy", r["policy"]["verdict"])
    col3.metric("Sentiment", r["sentiment"]["sentiment"])
    st.markdown(f"**Policy reason:** {r['policy']['reason']}")
    st.subheader("✍️ Draft / Action")
    st.markdown(r["draft"]["draft"])
