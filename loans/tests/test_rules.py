from loans.rules import assess

def applicant(**changes):
    base = {"monthly_income": 100_000, "existing_emi": 0, "past_defaults": 0,
            "employment_type": "salaried", "loan_amount": 100_000,
            "tenure_months": 12, "interest_rate_pct": 12}
    base.update(changes)
    return base

def test_good_applicant_approved():
    assert assess(applicant())["decision"] == "APPROVE"

def test_high_foir_rejected():
    result = assess(applicant(monthly_income=50_000, existing_emi=20_000, loan_amount=1_000_000))
    assert result["decision"] == "REJECT"

def test_one_default_goes_to_review():
    assert assess(applicant(past_defaults=1))["decision"] == "REVIEW"

def test_two_defaults_rejected():
    assert assess(applicant(past_defaults=2))["decision"] == "REJECT"

def test_job_type_can_change_decision():
    base = applicant(existing_emi=35_000)   # FOIR ~44%
    assert assess(base)["decision"] == "APPROVE"                                # salaried: 15
    assert assess({**base, "employment_type": "business"})["decision"] == "REVIEW"  # 15 + 10 = 25