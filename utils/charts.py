import plotly.express as px

def consumption_chart(frame):
    return px.line(frame, x="date", y="consumption_kwh", markers=True,
                   title="Electricity consumption", template="plotly_dark")
