import streamlit as st
from pathlib import Path
from database.connection import init_db
from modules.dashboard import render_dashboard
from modules.meter import render_meter, render_history
from modules.energy import render_energy
from modules.predictions import render_predictions
from modules.billing import render_billing
from modules.insights import render_insights
from modules.data_management import render_data_management

st.set_page_config(page_title="AI Smart Energy Predictor", page_icon="⚡", layout="wide")
init_db()
css = Path(__file__).parent / "assets" / "style.css"
if css.exists():
    st.markdown(css.read_text(encoding="utf-8"), unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ⚡ ENERGY AI")
    st.caption("Smart electricity monitoring")
    page = st.radio("Navigation", [
        "Dashboard", "Energy Monitoring", "Meter Reading & Bill Calculator",
        "Meter Reading History", "AI Predictions", "Bill Calculator",
        "Consumption Alerts & Recommendations", "Data Management", "Settings", "About Project"
    ])
    st.divider()
    st.caption("AI Smart Energy Consumption Predictor")

if page == "Dashboard":
    render_dashboard()
elif page == "Energy Monitoring":
    render_energy()
elif page == "Meter Reading & Bill Calculator":
    render_meter()
elif page == "Meter Reading History":
    render_history()
elif page == "AI Predictions":
    render_predictions()
elif page == "Bill Calculator":
    render_billing()
elif page == "Consumption Alerts & Recommendations":
    render_insights()
elif page == "Data Management":
    render_data_management()
elif page == "Settings":
    st.title("⚙️ Settings")
    st.info("Configure tariff values on the meter and bill calculator pages. Keep rates updated from your latest utility bill.")
elif page == "About Project":
    st.title("About AI Smart Energy Consumption Predictor")
    st.write("A Python and machine-learning based electricity monitoring system with meter reading calculations, configurable bill estimates, historical analytics, and monthly forecasting.")
    st.write("Technology: Python, Streamlit, Pandas, NumPy, Plotly, Scikit-learn, SQLAlchemy, SQLite.")
