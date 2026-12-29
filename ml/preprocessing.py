import pandas as pd

def clean_energy_data(frame):
    required = {"date", "consumption_kwh"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    data = frame.copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["consumption_kwh"] = pd.to_numeric(data["consumption_kwh"], errors="coerce")
    data = data.dropna(subset=["date", "consumption_kwh"])
    data = data[data["consumption_kwh"] >= 0].sort_values("date")
    return data
