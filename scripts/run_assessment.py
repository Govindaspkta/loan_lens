import pandas as pd
from loans.rules import assess

df = pd.read_csv("data/applicants.csv")

foirs = []
scores = []
decisions = []

for row in df.to_dict("records"):
    result = assess(row)
    foirs.append(result["foir"])
    scores.append(result["risk_score"])
    decisions.append(result["decision"])

df["foir"] = foirs
df["risk_score"] = scores
df["decision"] = decisions

df.to_csv("data/assessed.csv", index=False)

print(df["decision"].value_counts())
print(df.groupby("loan_type")["decision"].value_counts(normalize=True).round(2))