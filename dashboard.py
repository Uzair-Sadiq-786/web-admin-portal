import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data import records_frame
from database.connection import get_session
from database.models import MeterReading, BillCalculation

def render_dashboard():
    st.title("⚡ Smart Energy Overview")
    st.caption("Monitor electricity use, understand trends, and plan ahead.")
    df = records_frame()
    session = get_session()
    try:
        readings = session.query(MeterReading).order_by(MeterReading.current_date.desc()).limit(5).all()
        bills = session.query(BillCalculation).order_by(BillCalculation.calculated_at.desc()).limit(1).all()
        latest_bill = bills[0].total_bill if bills else 0
    finally:
        session.close()
    total = float(df.consumption_kwh.sum()) if not df.empty else 0
    avg = float(df.consumption_kwh.mean()) if not df.empty else 0
    month = str(__import__("datetime").date.today())[:7]
    current = float(df[pd_to_month(df.date) == month].consumption_kwh.sum()) if not df.empty else 0
    c = st.columns(4)
    c[0].metric("Total Consumption", f"{total:,.1f} kWh")
    c[1].metric("This Month", f"{current:,.1f} kWh")
    c[2].metric("Daily Average", f"{avg:,.1f} kWh")
    c[3].metric("Latest Saved Bill", f"Rs. {latest_bill:,.0f}")
    st.subheader("Consumption analytics")
    if not df.empty:
        daily = df.groupby("date", as_index=False).consumption_kwh.sum()
        st.plotly_chart(px.area(daily, x="date", y="consumption_kwh", title="Daily electricity consumption",
                                template="plotly_dark"))
        monthly = df.assign(month=pd.to_datetime(df.date).dt.to_period("M").astype(str)).groupby("month", as_index=False).consumption_kwh.sum()
        st.plotly_chart(px.bar(monthly, x="month", y="consumption_kwh", title="Monthly consumption",
                               template="plotly_dark"))
    else:
        st.info("Add meter readings or energy records to populate your dashboard.")
    st.subheader("Recent meter readings")
    if readings:
        st.dataframe(pd.DataFrame([{"Meter": r.meter_id, "Previous": r.previous_reading,
            "Current": r.current_reading, "Units": r.units_consumed, "Date": r.current_date} for r in readings]), hide_index=True)
    else:
        st.caption("No meter readings saved yet.")

def pd_to_month(series):
    return pd.to_datetime(series).dt.to_period("M").astype(str)
