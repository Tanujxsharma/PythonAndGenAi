def calculate_net_salary(gross, tax_rate):
    """Return salary after deducting tax_rate percent from gross."""
    return gross - (gross * tax_rate / 100)

