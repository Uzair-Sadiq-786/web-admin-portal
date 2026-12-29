# AI Smart Energy Consumption Predictor

A Streamlit application for electricity monitoring, meter-reading based unit calculation, configurable bill estimation, historical analytics, consumption alerts, and monthly ML forecasting.

## Windows CMD setup

1. Install Python 3.11 or newer and select **Add Python to PATH**.
2. Extract this folder.
3. In CMD, run `run_project.bat` inside the folder (the first run installs libraries).
4. Stop the server with `CTRL+C`.

Manual CMD commands (run inside the extracted project folder):

```bat
python --version
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -c "from database.connection import init_db; init_db()"
streamlit run app.py
```

## Meter reading calculation

Units = (Current meter reading - Previous meter reading) × Meter multiplier.

Bill estimate = base unit cost + fixed charges + additional charges + configured tax.

Enter tariff values from your current electricity bill. The app does not assume current government or utility tariffs. The calculated amount is an estimate, not an official bill.

## AI prediction

The model compares Linear Regression and Random Forest using a chronological holdout split and reports MAE, RMSE and R². At least 30 valid dated consumption records are required. The model is an estimate and cannot guarantee future usage.

## Data

You can manually add records under Energy Monitoring or import CSV/Excel from Data Management. Imported CSV/Excel files must contain `date` and `consumption_kwh` columns (the included sample file uses `daily_consumption_kwh`, which is also accepted). Synthetic sample data is included in `data/sample_energy_data.csv` and must not be mistaken for real meter readings.

## Project technology

Python, Streamlit, Pandas, NumPy, Plotly, Scikit-learn, SQLAlchemy, SQLite, Joblib, OpenPyXL, ReportLab and Pytest.
