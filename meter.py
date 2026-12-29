import streamlit as st
from datetime import date
from database.connection import get_session
from database.models import MeterReading, BillCalculation
from utils.billing import calculate_units, calculate_bill

def render_meter():
    st.title("🔌 Meter Reading & Bill Calculator")
    st.write("Enter your previous and current meter readings. Units and estimated bill are calculated automatically.")
    with st.form("meter_form"):
        a,b = st.columns(2)
        meter_id = a.text_input("Meter ID / Reference", "Main Meter")
        multiplier = b.number_input("Meter multiplier", min_value=0.001, value=1.0, step=0.1)
        c,d = st.columns(2)
        previous = c.number_input("Previous meter reading", min_value=0.0, value=0.0, step=1.0)
        current = d.number_input("Current meter reading", min_value=0.0, value=0.0, step=1.0)
        e,f = st.columns(2)
        prev_date = e.date_input("Previous reading date", value=date.today().replace(day=1))
        curr_date = f.date_input("Current reading date", value=date.today())
        st.markdown("#### Tariff settings")
        g,h,i = st.columns(3)
        rate = g.number_input("Price per unit (Rs.)", min_value=0.0, value=0.0, step=1.0)
        fixed = h.number_input("Fixed charges (Rs.)", min_value=0.0, value=0.0, step=100.0)
        additional = i.number_input("Additional charges (Rs.)", min_value=0.0, value=0.0, step=100.0)
        tax = st.number_input("Tax (%)", min_value=0.0, value=0.0, step=1.0)
        submitted = st.form_submit_button("Calculate & Save Reading", type="primary")
    if submitted:
        try:
            if curr_date <= prev_date:
                raise ValueError("Current reading date must be after previous reading date.")
            units = calculate_units(previous, current, multiplier)
            bill = calculate_bill(units, rate, fixed, additional, tax)
            session = get_session()
            try:
                overlap = session.query(MeterReading).filter(
                    MeterReading.meter_id == meter_id,
                    MeterReading.current_date >= prev_date,
                    MeterReading.current_date <= curr_date).first()
                if overlap:
                    raise ValueError("An overlapping reading period already exists for this meter.")
                reading = MeterReading(meter_id=meter_id, previous_reading=previous,
                    current_reading=current, multiplier=multiplier, units_consumed=units,
                    previous_date=prev_date, current_date=curr_date)
                session.add(reading)
                session.flush()
                session.add(BillCalculation(meter_reading_id=reading.id, units=units, rate=rate,
                    base_cost=bill["base_cost"], fixed_charges=fixed, additional_charges=additional,
                    tax_amount=bill["tax_amount"], total_bill=bill["total"]))
                session.commit()
            finally:
                session.close()
            st.success("Meter reading and bill saved successfully.")
            st.metric("Units consumed", f"{units:,.2f} units")
            st.metric("Estimated bill", f"Rs. {bill['total']:,.2f}")
            st.write({"Base cost": bill["base_cost"], "Fixed charges": fixed,
                      "Additional charges": additional, "Tax": bill["tax_amount"]})
            try:
                from io import BytesIO
                from reportlab.lib.pagesizes import A4
                from reportlab.pdfgen import canvas
                pdf_buffer = BytesIO()
                pdf = canvas.Canvas(pdf_buffer, pagesize=A4)
                pdf.setFont("Helvetica-Bold", 18)
                pdf.drawString(55, 790, "AI Smart Energy - Estimated Bill")
                pdf.setFont("Helvetica", 11)
                receipt_lines = [
                    f"Meter reference: {meter_id}",
                    f"Billing period: {prev_date} to {curr_date}",
                    f"Previous reading: {previous}",
                    f"Current reading: {current}",
                    f"Meter multiplier: {multiplier}",
                    f"Units consumed: {units:.2f}",
                    f"Rate per unit: Rs. {rate:.2f}",
                    f"Base cost: Rs. {bill['base_cost']:.2f}",
                    f"Fixed charges: Rs. {fixed:.2f}",
                    f"Additional charges: Rs. {additional:.2f}",
                    f"Tax: Rs. {bill['tax_amount']:.2f}",
                    f"TOTAL ESTIMATED BILL: Rs. {bill['total']:.2f}",
                    "This is an estimate, not an official utility bill."
                ]
                y = 750
                for line in receipt_lines:
                    pdf.drawString(55, y, line)
                    y -= 27
                pdf.save()
                pdf_buffer.seek(0)
                st.download_button("Download estimated bill PDF", pdf_buffer.getvalue(),
                                   "estimated_electricity_bill.pdf", "application/pdf")
            except Exception as pdf_error:
                st.warning(f"PDF receipt is unavailable: {pdf_error}")
            st.info("This is an estimate. Actual utility bills may include other adjustments and taxes.")
        except Exception as exc:
            st.error(str(exc))

def render_history():
    import pandas as pd
    st.title("📚 Meter Reading History")
    session = get_session()
    try:
        rows = session.query(MeterReading).order_by(MeterReading.current_date.desc()).all()
        data = [{"ID":r.id, "Meter":r.meter_id, "Previous":r.previous_reading,
                 "Current":r.current_reading, "Units":r.units_consumed,
                 "From":r.previous_date, "To":r.current_date} for r in rows]
        st.dataframe(pd.DataFrame(data), hide_index=True)
        if data:
            csv = pd.DataFrame(data).to_csv(index=False).encode("utf-8")
            st.download_button("Download history CSV", csv, "meter_reading_history.csv", "text/csv")
            selected = st.number_input("Enter reading ID to delete", min_value=0, step=1)
            if st.button("Delete selected reading"):
                row = session.get(MeterReading, int(selected))
                if row:
                    session.delete(row)
                    session.commit()
                    st.success("Reading deleted. Refresh the page to update the table.")
                else:
                    st.warning("Reading ID not found.")
    finally:
        session.close()
