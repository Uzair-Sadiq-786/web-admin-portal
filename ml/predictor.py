import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from joblib import dump, load
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "energy_model.joblib"

def features(frame):
    df = frame.copy()
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")
    df["day"] = df.date.dt.day
    df["month"] = df.date.dt.month
    df["year"] = df.date.dt.year
    df["weekday"] = df.date.dt.weekday
    df["dayofyear"] = df.date.dt.dayofyear
    return df[["day", "month", "year", "weekday", "dayofyear"]]

def train_model(frame):
    if len(frame) < 30:
        raise ValueError("At least 30 dated consumption records are required for model training.")
    df = frame[["date", "consumption_kwh"]].dropna().sort_values("date").copy()
    X = features(df)
    y = df["consumption_kwh"].astype(float)
    split = max(20, int(len(df) * 0.8))
    if split >= len(df):
        split = len(df) - 1
    models = {"Linear Regression": LinearRegression(),
              "Random Forest": RandomForestRegressor(n_estimators=180, random_state=42, min_samples_leaf=2)}
    scores = {}
    best, best_mae = None, float("inf")
    for name, model in models.items():
        model.fit(X.iloc[:split], y.iloc[:split])
        pred = model.predict(X.iloc[split:])
        mae = mean_absolute_error(y.iloc[split:], pred)
        rmse = mean_squared_error(y.iloc[split:], pred) ** 0.5
        r2 = r2_score(y.iloc[split:], pred) if len(y.iloc[split:]) > 1 else 0.0
        scores[name] = {"MAE": float(mae), "RMSE": float(rmse), "R2": float(r2)}
        if mae < best_mae:
            best, best_mae = (name, model), mae
    MODEL_PATH.parent.mkdir(exist_ok=True)
    dump({"name": best[0], "model": best[1]}, MODEL_PATH)
    return scores, best[0]

def forecast_months(frame, months=3):
    if len(frame) < 30:
        raise ValueError("At least 30 records are required for forecasting.")
    if MODEL_PATH.exists():
        bundle = load(MODEL_PATH)
        model, name = bundle["model"], bundle["name"]
    else:
        _, name = train_model(frame)
        bundle = load(MODEL_PATH)
        model = bundle["model"]
    last = pd.to_datetime(frame["date"]).max()
    dates = pd.date_range(last + pd.Timedelta(days=1), periods=months*30, freq="D")
    X = features(pd.DataFrame({"date": dates}))
    pred = np.maximum(model.predict(X), 0)
    out = pd.DataFrame({"date": dates, "predicted_kwh": pred})
    out["month"] = out["date"].dt.to_period("M").astype(str)
    return out.groupby("month", as_index=False)["predicted_kwh"].sum(), name
