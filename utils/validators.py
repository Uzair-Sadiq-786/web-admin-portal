def validate_meter_period(previous_date, current_date):
    if current_date <= previous_date:
        raise ValueError("Current reading date must be after previous reading date.")
