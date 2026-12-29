import streamlit as st
from datetime import date
from utils.data import add_energy_record, records_frame
from database.connection import get_session
from database.models import EnergyRecord

def render_energy():
    st.title("📈 Energy Monitoring")
    with st.form("energy_record"):
        d = st.date_input("Record date", date.today())
        kwh = st.number_input("Daily consumption (kWh)", min_value=0.0, step=0.5)
        home = st.text_input("Household / Location", "Home")
        temp = st.number_input("Temperature (°C)", value=25.0)
        notes = st.text_input("Notes")
        ok = st.form_submit_button("Save energy record")
    if ok:
        try:
            add_energy_record(d, kwh, home, temp, notes)
            st.success("Energy record saved.")
        except Exception as e:
            st.error(str(e))
    df = records_frame()
    if not df.empty:
        st.dataframe(df, hide_index=True)
        st.download_button("Export CSV", df.to_csv(index=False).encode(), "energy_records.csv", "text/csv")
