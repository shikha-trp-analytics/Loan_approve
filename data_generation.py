# data_generation.py
import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

os.makedirs("data", exist_ok=True)
np.random.seed(42)
n = 1000

df = pd.DataFrame({
    "age": np.random.randint(21, 65, n),
    "income": np.random.randint(20000, 150000, n),
    "loan_amount": np.random.randint(5000, 50000, n),
    "loan_term_months": np.random.choice([12, 24, 36, 48, 60], n),
    "credit_score": np.random.randint(300, 850, n),
    "employment_years": np.random.randint(0, 30, n),
    "existing_debt": np.random.randint(0, 20000, n),
    "dependents": np.random.randint(0, 5, n),
    "education": np.random.choice(["graduate", "not_graduate"], n),
    "self_employed": np.random.choice(["yes", "no"], n),
})

debt_ratio = df["existing_debt"] / df["income"]
score = (
    (df["credit_score"] > 650).astype(int) * 3
    + (debt_ratio < 0.3).astype(int) * 2
    + (df["employment_years"] > 2).astype(int) * 1
    + (df["income"] > 50000).astype(int) * 1
)
df["approved"] = (
    (df["credit_score"] >= 650)
    & (debt_ratio < 0.35)
    & (df["employment_years"] >= 2)
    & (df["income"] >= 30000)
).astype(int)

train_df, test_df = train_test_split(df, test_size=0.2, random_state=42, stratify=df["approved"])

train_df.to_csv("data/loan_data.csv", index=False)
test_df.to_csv("data/test_data.csv", index=False)

print(f"Saved data/loan_data.csv ({len(train_df)} rows)")
print(f"Saved data/test_data.csv ({len(test_df)} rows)")