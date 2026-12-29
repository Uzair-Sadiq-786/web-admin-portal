import streamlit as st
import plotly.express as px
from utils.data import records_frame
from ml.predictor import train_model, forecast_months

def render_predictions():
    st.title("🤖 AI Energy Predictions")
    df = records_frame()
    if df.empty:
        st.warning("No energy records are available. Add records first.")
        return
    if len(df) < 30:
        st.warning(f"Only {len(df)} records found. At least 30 dated records are needed for the forecasting model.")
        return
    if st.button("Train / Refresh AI Model", type="primary"):
        try:
            scores, winner = train_model(df)
            st.success(f"Best model selected: {winner}")
            st.dataframe([{"Model":k, **v} for k,v in scores.items()])
        except Exception as e:
            st.error(str(e))
    months = st.slider("Forecast horizon (months)", 1, 6, 3)
    if st.button("Generate Monthly Forecast"):
        try:
            forecast, name = forecast_months(df, months)
            st.success(f"Forecast generated using {name}. This is an estimate, not a guarantee.")
            st.dataframe(forecast.round(2), hide_index=True)
            st.plotly_chart(px.bar(forecast, x="month", y="predicted_kwh",
                title="Predicted monthly consumption", template="plotly_dark"))
        except Exception as e:
            st.error(str(e))
