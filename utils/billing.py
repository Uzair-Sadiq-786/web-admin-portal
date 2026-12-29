def calculate_units(previous, current, multiplier=1.0):
    values = [previous, current, multiplier]
    if any(v is None for v in values):
        raise ValueError("All meter values are required.")
    if previous < 0 or current < 0 or multiplier <= 0:
        raise ValueError("Readings must be non-negative and multiplier must be greater than zero.")
    if current < previous:
        raise ValueError("Current reading cannot be smaller than previous reading.")
    return round((current - previous) * multiplier, 3)

def calculate_bill(units, rate, fixed=0, additional=0, tax_percent=0):
    if min(units, rate, fixed, additional, tax_percent) < 0:
        raise ValueError("Bill inputs cannot be negative.")
    base = units * rate
    taxable = base + fixed + additional
    tax = taxable * tax_percent / 100
    return {
        "units": round(units, 3),
        "base_cost": round(base, 2),
        "fixed_charges": round(fixed, 2),
        "additional_charges": round(additional, 2),
        "tax_amount": round(tax, 2),
        "total": round(taxable + tax, 2),
    }
