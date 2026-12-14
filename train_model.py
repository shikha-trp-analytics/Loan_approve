# train_model.py
import os
import json
import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

os.makedirs("models", exist_ok=True)

train_df = pd.read_csv("data/loan_data.csv")
test_df = pd.read_csv("data/test_data.csv")

X_train = train_df.drop("approved", axis=1)
y_train = train_df["approved"]
X_test = test_df.drop("approved", axis=1)
y_test = test_df["approved"]

numeric_features = [
    "age", "income", "loan_amount", "loan_term_months",
    "credit_score", "employment_years", "existing_debt", "dependents"
]
categorical_features = ["education", "self_employed"]

preprocessor = ColumnTransformer([
    ("num", StandardScaler(), numeric_features),
    ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), categorical_features)
])

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(n_estimators=100, random_state=42))
])

pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)
metrics = {
    "accuracy": round(float(accuracy_score(y_test, y_pred)), 4),
    "precision": round(float(precision_score(y_test, y_pred)), 4),
    "recall": round(float(recall_score(y_test, y_pred)), 4),
    "f1_score": round(float(f1_score(y_test, y_pred)), 4),
    "train_rows": len(train_df),
    "test_rows": len(test_df)
}

joblib.dump(pipeline, "models/loan_approval_pipeline.pkl")
with open("models/metrics.json", "w") as f:
    json.dump(metrics, f, indent=2)

print("Training complete. Metrics saved to models/metrics.json")
print(json.dumps(metrics, indent=2))