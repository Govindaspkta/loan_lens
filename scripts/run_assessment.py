import pandas as pd
from loans.rules import assess

df = pd.read_csv("data/applicants.csv")
results = pd.DataFrame([assess(row) for row in df.to_dict("records")])
out = pd.concat([df, results[["foir", "risk_score", "decision"]]], axis=1)
out.to_csv("data/assessed.csv", index=False)

print(out["decision"].value_counts())
print(out.groupby("loan_type")["decision"].value_counts(normalize=True).round(2))
