# app.py
import joblib
import pandas as pd
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import Literal

app = FastAPI(title="Credit Card Loan Approval System")

pipeline = joblib.load("models/loan_approval_pipeline.pkl")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


class LoanApplication(BaseModel):
    age: int
    income: int
    loan_amount: int
    loan_term_months: int
    credit_score: int
    employment_years: int
    existing_debt: int
    dependents: int
    education: Literal["graduate", "not_graduate"]
    self_employed: Literal["yes", "no"]


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {})


@app.post("/predict")
def predict(application: LoanApplication):
    df = pd.DataFrame([application.model_dump()])
    pred = int(pipeline.predict(df)[0])
    proba = float(pipeline.predict_proba(df)[0][1])
    return {
        "approved": pred == 1,
        "decision": "APPROVED" if pred == 1 else "REJECTED",
        "approval_probability": round(proba, 4)
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)