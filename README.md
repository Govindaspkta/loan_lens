# LoanLens: Loan Eligibility & Risk Assessment

LoanLens takes a loan applicant's details, calculates the monthly payment (EMI),
checks whether the applicant can afford it, scores the risk, and returns
APPROVE / REVIEW / REJECT with the reasons.

Built for the Cognify System finance internship task.

## How it works

    applicant -> EMI -> FOIR (affordability) -> risk points -> decision + reasons

1. EMI: reducing-balance formula, the fixed monthly payment that clears the loan.
2. FOIR: (new EMI + existing EMIs) / monthly income.
3. Risk points: affordability, past defaults and employment type each add points.
4. Decision: below 20 points = APPROVE, 20 to 39 = REVIEW, 40 or more = REJECT.

| Factor | Condition | Points |
|---|---|---|
| FOIR | up to 40% | 0 |
| FOIR | 40% to 50% | 20 |
| FOIR | above 50% | 40 |
| Past defaults | 0 / 1 / 2+ | 0 / 20 / 40 |
| Employment | salaried / self-employed / business | 0 / 5 / 10 |

## How the data was built

Real data: data/bank_rates.csv holds home, vehicle and personal loan interest
rates for 5 Nepali banks (Nabil, Rastriya Banijya, Nepal Bank, Nepal Investment
Mega, Global IME), collected for Mangsir 2083 (Nov-Dec 2026) from
[FILL IN: where the rates came from]. [FILL IN: full rates or base rate + premium?]

Synthetic data: scripts/generate_applicants.py creates 3,000 fake applicants
(random.seed(42), so the dataset is reproducible):

- monthly income: random between 25,000 and 200,000 NPR
- loan type: home, vehicle or personal, chosen at random
- loan amount: a multiple of monthly income (home 20-50x, vehicle 4-15x, personal 2-8x)
- tenure: home 10/15/20 years, vehicle 3/5/7 years, personal 1/2/3/5 years
- interest rate: the average of the real bank rates for that loan type
- existing EMI: 40% of applicants have one, equal to 5-35% of income
- past defaults: 85% none, 11% one, 4% two
- age 21-60 and employment type chosen at random

The real rates connect to the synthetic data through the interest rate column.

Tuning: my first version used larger loan multiples (home 40-120x) and rejected
55% of applicants. The cause was that requested loans were too large for the
incomes, with EMIs above 50% of income. I lowered the multiples to realistic
requests. I did not change the decision rules to hit a target.

## Results on the simulated data

3,000 applicants: 1,838 approved (61%), 565 review (19%), 597 rejected (20%).
Approval rate by loan type: home 53%, personal 63%, vehicle 67%.
Average FOIR: 31.6%.

These numbers describe my simulated applicants under my assumptions.
They are not facts about real borrowers.

## Run it

    git clone [YOUR REPO URL]
    cd loan_lens
    python3 -m venv venv
    source venv/bin/activate
    python -m pip install -r requirements.txt

    python -m pytest                        # 6 tests
    python -m scripts.generate_applicants   # creates data/applicants.csv
    python -m scripts.run_assessment        # creates data/assessed.csv
    python manage.py runserver

## API

POST /api/assess/ assesses one applicant:

    curl -X POST http://127.0.0.1:8000/api/assess/ \
      -H "Content-Type: application/json" \
      -d '{"monthly_income": 60000, "existing_emi": 10000, "past_defaults": 0,
           "employment_type": "salaried", "loan_type": "personal",
           "loan_amount": 500000, "tenure_months": 36}'

Response:

    {"emi": 15319.95, "foir": 0.422, "risk_score": 20, "decision": "REVIEW",
     "reasons": ["FOIR is 42%, above the 40% comfortable limit"]}

interest_rate_pct is optional. If left out, the average real bank rate for the
loan type is used. Invalid input (negative income, unknown loan type) returns a
400 error.

GET /api/stats/ returns a summary of the 3,000 assessed applicants.

The API does not use a database, so Django's migration warning can be ignored.

## Project structure

    data/bank_rates.csv              real interest rates
    loans/finance.py                 EMI calculation
    loans/rules.py                   FOIR, risk points, decision
    loans/serializers.py, views.py   API
    scripts/generate_applicants.py   synthetic data
    scripts/run_assessment.py        assess all applicants
    loans/tests/                     unit tests

## Assumptions and limitations

- The FOIR limits (40% / 50%), point weights and decision cut-offs are my own
  assumptions based on typical banking practice, not any bank's real policy.
- Applicants are simulated: income is uniform (real incomes are skewed), and
  defaults, existing EMIs and income are generated independently of each other.
- Job type is a rough proxy for income stability. It ignores business size,
  assets and collateral.
- The risk score is rule-based. No machine learning model is used, because
  labels generated from my own rules would just teach a model those rules.
- The bank rates are a snapshot and change over time.

## Note on tools

I used an AI assistant (Claude) while building this and went through each part myself.
