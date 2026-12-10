
import joblib
import pandas as pd
import json
import sys

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from Backend.ml.preprocessing import clean_data

# Project paths
MODEL_DIR = PROJECT_ROOT / "Backend" / "ml" / "models"

MODEL_PATH = MODEL_DIR / "churn_model.joblib"
INFO_PATH = MODEL_DIR / "model_info.json"

# Load model and metadata
model = joblib.load(MODEL_PATH)

with open(INFO_PATH, "r") as file:
    model_info = json.load(file)


# Prediction function
def predict_customer(customer_data: dict):

    df = pd.DataFrame([customer_data])

    # Apply common preprocessing
    df = clean_data(df)

    # Match training features
    expected_columns = model.feature_names_in_
    df = df.reindex(columns=expected_columns)

    # Predict probability
    probability = model.predict_proba(df)[0][1]

    prediction = "Yes" if probability >= 0.5 else "No"

    return {
        "churn_probability": round(float(probability), 4),
        "churn_prediction": prediction,
        "model_version": model_info["model_version"]
    }
