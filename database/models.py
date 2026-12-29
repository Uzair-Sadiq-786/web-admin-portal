from sqlalchemy import Column, Integer, Float, String, Date, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database.connection import Base

class EnergyRecord(Base):
    __tablename__ = "energy_records"
    id = Column(Integer, primary_key=True)
    record_date = Column(Date, nullable=False, index=True)
    household_id = Column(String(80), default="Home")
    consumption_kwh = Column(Float, nullable=False)
    temperature = Column(Float, nullable=True)
    notes = Column(Text, default="")

class MeterReading(Base):
    __tablename__ = "meter_readings"
    id = Column(Integer, primary_key=True)
    meter_id = Column(String(80), nullable=False, default="Main Meter")
    previous_reading = Column(Float, nullable=False)
    current_reading = Column(Float, nullable=False)
    multiplier = Column(Float, default=1.0)
    units_consumed = Column(Float, nullable=False)
    previous_date = Column(Date, nullable=False)
    current_date = Column(Date, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    bill = relationship("BillCalculation", back_populates="reading", uselist=False, cascade="all, delete-orphan")

class BillCalculation(Base):
    __tablename__ = "bill_calculations"
    id = Column(Integer, primary_key=True)
    meter_reading_id = Column(Integer, ForeignKey("meter_readings.id"), nullable=True)
    units = Column(Float, nullable=False)
    rate = Column(Float, nullable=False)
    base_cost = Column(Float, nullable=False)
    fixed_charges = Column(Float, default=0)
    additional_charges = Column(Float, default=0)
    tax_amount = Column(Float, default=0)
    total_bill = Column(Float, nullable=False)
    calculated_at = Column(DateTime, default=datetime.utcnow)
    reading = relationship("MeterReading", back_populates="bill")

class Prediction(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key=True)
    target_month = Column(String(7), nullable=False)
    predicted_kwh = Column(Float, nullable=False)
    model_name = Column(String(100), default="Random Forest")
    created_at = Column(DateTime, default=datetime.utcnow)

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True)
    alert_date = Column(Date, nullable=False)
    message = Column(Text, nullable=False)
    severity = Column(String(20), default="warning")

class Recommendation(Base):
    __tablename__ = "recommendations"
    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    message = Column(Text, nullable=False)
    estimated_saving_kwh = Column(Float, default=0)
