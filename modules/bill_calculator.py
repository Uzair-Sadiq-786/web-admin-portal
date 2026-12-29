import streamlit as st
from utils.billing import calculate_bill

def render_billing():
    st.title("🧾 Electricity Bill Calculator")
    st.caption("Use this for a manual estimate when you already know the consumed units.")
    with st.form("manual_bill"):
        units = st.number_input("Units consumed (kWh)", min_value=0.0, step=1.0)
        rate = st.number_input("Price per unit (Rs.)", min_value=0.0, step=1.0)
        fixed = st.number_input("Fixed charges (Rs.)", min_value=0.0)
        extra = st.number_input("Additional charges (Rs.)", min_value=0.0)
        tax = st.number_input("Tax (%)", min_value=0.0)
        go = st.form_submit_button("Calculate estimated bill", type="primary")
    if go:
        result = calculate_bill(units, rate, fixed, extra, tax)
        st.metric("Estimated total", f"Rs. {result['total']:,.2f}")
        st.json(result)
