

def calculate_emi(principal, annual_rate_pct, tenure_months):
    """Reducing-balance EMI: P * r * (1+r)^n / ((1+r)^n - 1)"""
    r = annual_rate_pct / 12 / 100          # monthly interest rate
    if r == 0:
        return principal / tenure_months
    factor = (1 + r) ** tenure_months
    return principal * r * factor / (factor - 1)