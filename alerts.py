import streamlit as st
from utils.data import records_frame

def render_insights():
    st.title("🚨 Consumption Alerts & Smart Recommendations")
    df = records_frame()
    if df.empty:
        st.info("Add energy records to receive data-based alerts and recommendations.")
        return
    mean = df.consumption_kwh.mean()
    threshold = mean * 1.5
    high = df[df.consumption_kwh > threshold]
    st.subheader("High consumption days")
    if high.empty:
        st.success("No unusually high days found using the current 1.5× average threshold.")
    else:
        st.dataframe(high, hide_index=True)
    st.subheader("Smart recommendations")
    if mean > 0:
        st.write(f"Your average recorded daily use is **{mean:.2f} kWh**.")
        if not high.empty:
            st.warning(f"{len(high)} day(s) were above 1.5 times your average. Review appliances and usage on those dates.")
        st.write("Compare the same billing periods month to month and check high-load appliances during peak usage.")
        st.caption("Recommendations are based on the available records; they are not appliance-level diagnoses.")
