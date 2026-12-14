# Credit Card Loan Approval System

## Project Structure
- `data_generation.py` — Generates synthetic training & test datasets into `data/`
- `train_model.py` — Trains Random Forest pipeline and saves to `models/`
- `test_model.py` — Evaluates saved pipeline and writes `models/evaluation_metrics.json`
- `app.py` — FastAPI server serving the UI and `/predict` endpoint

## Setup
pip install -r requirements.txt

## Run Order
python data_generation.py
python train_model.py
python test_model.py
python app.py

Open http://localhost:8000