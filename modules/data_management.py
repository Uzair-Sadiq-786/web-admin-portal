import streamlit as st
import pandas as pd
from datetime import date
from database.connection import get_session
from database.models import EnergyRecord
from utils.data import records_frame

def render_data_management():
    st.title("🗂️ Data Management")
    uploaded = st.file_uploader("Import energy records (CSV or Excel)", type=["csv","xlsx"])
    if uploaded:
        try:
            df = pd.read_csv(uploaded) if uploaded.name.lower().endswith(".csv") else pd.read_excel(uploaded)
            if "consumption_kwh" not in df.columns and "daily_consumption_kwh" in df.columns:
                df = df.rename(columns={"daily_consumption_kwh": "consumption_kwh"})
            required = {"date", "consumption_kwh"}
            if not required.issubset(df.columns):
                st.error("File must contain date and consumption_kwh (or daily_consumption_kwh) columns.")
            else:
                df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.date
                df["consumption_kwh"] = pd.to_numeric(df["consumption_kwh"], errors="coerce")
                df = df.dropna(subset=["date","consumption_kwh"])
                session = get_session()
                added = 0
                try:
                    for _, r in df.iterrows():
                        exists = session.query(EnergyRecord).filter_by(record_date=r["date"], household_id="Imported").first()
                        if not exists and r["consumption_kwh"] >= 0:
                            session.add(EnergyRecord(record_date=r["date"], consumption_kwh=float(r["consumption_kwh"]), household_id="Imported"))
                            added += 1
                    session.commit()
                finally:
                    session.close()
                st.success(f"Imported {added} new record(s).")
                st.dataframe(df)
        except Exception as e:
            st.error(f"Could not import file: {e}")
    df = records_frame()
    if not df.empty:
        from io import BytesIO
        excel_buffer = BytesIO()
        df.to_excel(excel_buffer, index=False, engine="openpyxl")
        st.download_button("Export all energy records (CSV)", df.to_csv(index=False).encode(), "energy_records.csv", "text/csv")
        st.download_button("Export all energy records (Excel)", excel_buffer.getvalue(), "energy_records.xlsx",
                           "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
