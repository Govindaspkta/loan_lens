from loans.finance import calculate_emi

def test_emi_known_value():
    assert round(calculate_emi(1_000_000, 12, 12)) == 88849

def test_emi_zero_rate():
    assert calculate_emi(120000, 0, 12) == 10000