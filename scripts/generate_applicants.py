"""Generate synthetic loan applicants for LoanLens.

Real input : data/bank_rates.csv (collected by hand from bank websites)
Synthetic  : applicant profiles, generated randomly with simple rules.
"""
import random
import pandas as pd

from loans.finance import calculate_emi

random.seed(42)   # same seed -> same dataset every run
N = 3000

# Average real interest rate per loan type, from your CSV
rates = pd.read_csv("data/bank_rates.csv")
avg_rate = rates[["home", "vehicle", "personal"]].mean().to_dict()
# For each loan type: how many months of income people borrow, and tenure options
LOANS = {
    "home":     {"months_of_income": (40, 120), "tenures": [120, 180, 240]},
    "vehicle":  {"months_of_income": (10, 30),  "tenures": [36, 60, 84]},
    "personal": {"months_of_income": (3, 12),   "tenures": [12, 24, 36, 60]},
}


def make_applicant(i):
    income = random.randint(25, 200) * 1000          # monthly income, NPR
    loan_type = random.choice(list(LOANS))
    rule = LOANS[loan_type]

    amount = income * random.randint(*rule["months_of_income"])
    amount = round(amount, -4)                       # round to nearest 10,000
    tenure = random.choice(rule["tenures"])
    rate = avg_rate[loan_type]

    # 40% of applicants already pay some EMI (5-35% of income)
    existing_emi = 0
    if random.random() < 0.4:
        existing_emi = round(income * random.uniform(0.05, 0.35), -2)

    return {
        "applicant_id": i,
        "age": random.randint(21, 60),
        "employment_type": random.choice(["salaried", "self_employed", "business"]),
        "monthly_income": income,
        "existing_emi": existing_emi,
        "past_defaults": random.choices([0, 1, 2], weights=[85, 11, 4])[0],
        "loan_type": loan_type,
        "loan_amount": amount,
        "tenure_months": tenure,
        "interest_rate_pct": rate,
        "proposed_emi": round(calculate_emi(amount, rate, tenure), 2),
    }


if __name__ == "__main__":
    df = pd.DataFrame([make_applicant(i) for i in range(1, N + 1)])
    df.to_csv("data/applicants.csv", index=False)
    print(df.describe().round(1))
    print(f"Saved {len(df)} applicants to data/applicants.csv")