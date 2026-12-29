import pandas as pd
from database.connection import get_session
from database.models import EnergyRecord

def records_frame():
    session = get_session()
    try:
        rows = session.query(EnergyRecord).order_by(EnergyRecord.record_date).all()
        return pd.DataFrame([{"date": r.record_date, "consumption_kwh": r.consumption_kwh,
                              "household_id": r.household_id, "temperature": r.temperature} for r in rows])
    finally:
        session.close()

def add_energy_record(record_date, consumption, household="Home", temperature=None, notes=""):
    if consumption < 0:
        raise ValueError("Consumption cannot be negative.")
    session = get_session()
    try:
        exists = session.query(EnergyRecord).filter_by(record_date=record_date, household_id=household).first()
        if exists:
            raise ValueError("A record already exists for this household and date.")
        session.add(EnergyRecord(record_date=record_date, consumption_kwh=float(consumption),
                                 household_id=household, temperature=temperature, notes=notes))
        session.commit()
    finally:
        session.close()
