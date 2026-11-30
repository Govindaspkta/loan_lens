"""LoanLens decision engine: EMI -> FOIR -> points -> decision + reasons."""
from loans.finance import calculate_emi


def calculate_foir(emi, existing_emi, income):
    """Share of monthly income that goes to loan payments."""
    return (emi + existing_emi) / income


def foir_points(foir):
    if foir <= 0.40:
        return 0
    if foir <= 0.50:
        return 15    
    return 40


def default_points(past_defaults):
    if past_defaults == 0:
        return 0
    if past_defaults == 1:
        return 20
    return 40


def job_points(employment_type):
    return {"salaried": 0, "self_employed": 5, "business": 10}[employment_type]


def decide(score):
    if score < 20:
        return "APPROVE"
    if score < 40:
        return "REVIEW"
    return "REJECT"


def assess(applicant):
    # Step 1: monthly payment
    emi = calculate_emi(
        applicant["loan_amount"], applicant["interest_rate_pct"], applicant["tenure_months"]
    )

    # Step 2: affordability
    foir = calculate_foir(emi, applicant["existing_emi"], applicant["monthly_income"])

     # Step 3: add up the risk points
    score = (
        foir_points(foir)
        + default_points(applicant["past_defaults"])
        + job_points(applicant["employment_type"])
    )

       # Step 4: explain in words
    reasons = []
    if foir > 0.50:
        reasons.append(f"FOIR is {foir:.0%}, above the 50% maximum")
    elif foir > 0.40:
        reasons.append(f"FOIR is {foir:.0%}, above the 40% comfortable limit")
    else:
        reasons.append(f"FOIR is {foir:.0%}, within the comfortable limit")
    if applicant["past_defaults"] > 0:
        reasons.append(f"{applicant['past_defaults']} past default(s)")
    if job_points(applicant["employment_type"]) > 0:
        reasons.append(f"{applicant['employment_type']} income is less steady than salaried")

        # Step 5: verdict
    return {
        "emi": round(emi, 2),
        "foir": round(foir, 3),
        "risk_score": score,
        "decision": decide(score),
        "reasons": reasons,
    }