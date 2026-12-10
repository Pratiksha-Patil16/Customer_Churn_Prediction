
import json
import logging
import subprocess
import sys
import importlib

from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from Backend.api.schemas import CustomerInput, PredictionResponse
from Backend.services import prediction_service
from Backend.database.db import (
    init_db,
    save_prediction,
    get_recent_predictions
)


# --------------------------------------------------
# 1. PROJECT PATHS AND LOGGING
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

TRAIN_SCRIPT = PROJECT_ROOT / "Backend" / "ml" / "train.py"

MODEL_DIR = PROJECT_ROOT / "Backend" / "ml" / "models"
INFO_PATH = MODEL_DIR / "model_info.json"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# --------------------------------------------------
# 2. CREATE FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="Customer Churn Prediction API",
    description="Predict customer churn using machine learning",
    version="1.0.0"
)


# --------------------------------------------------
# 3. CORS CONFIGURATION
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# 4. STARTUP
# --------------------------------------------------

@app.on_event("startup")
def startup_event():
    init_db()
    logger.info("Database initialized")


# --------------------------------------------------
# 5. GET /health
# --------------------------------------------------

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model_loaded": prediction_service.model is not None
    }


# --------------------------------------------------
# 6. POST /train
# --------------------------------------------------

@app.post("/train")
def train_model():

    try:

        result = subprocess.run(
            [sys.executable, str(TRAIN_SCRIPT)],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            timeout=300
        )

        if result.returncode != 0:
            logger.error("Training failed: %s", result.stderr)

            raise HTTPException(
                status_code=500,
                detail="Model training failed. Check server logs."
            )

        with open(INFO_PATH, "r") as file:
            model_info = json.load(file)

        importlib.reload(prediction_service)

        logger.info("Model retrained successfully")

        return {
            "status": "success",
            "model_version": model_info["model_version"],
            "model_type": model_info["model_type"],
            "validation_metrics": model_info["validation_metrics"]
        }

    except subprocess.TimeoutExpired:
        raise HTTPException(
            status_code=504,
            detail="Model training timed out."
        )

    except HTTPException:
        raise

    except Exception:
        logger.exception("Unexpected training error")

        raise HTTPException(
            status_code=500,
            detail="Unable to complete model training."
        )


# --------------------------------------------------
# 7. POST /predict
# --------------------------------------------------

@app.post("/predict", response_model=PredictionResponse)
def predict_customer(customer: CustomerInput):

    try:

        customer_data = customer.model_dump()

        result = prediction_service.predict_customer(customer_data)

        save_prediction(customer_data, result)

        logger.info("Customer prediction completed")

        return result

    except Exception:
        logger.exception("Prediction failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to generate customer prediction."
        )


# --------------------------------------------------
# 8. GET /model/info
# --------------------------------------------------

@app.get("/model/info")
def get_model_info():

    try:

        if not INFO_PATH.exists():
            raise HTTPException(
                status_code=503,
                detail="Model information is not available."
            )

        with open(INFO_PATH, "r") as file:
            model_info = json.load(file)

        return model_info

    except HTTPException:
        raise

    except Exception:
        logger.exception("Could not read model information")

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve model information."
        )


# --------------------------------------------------
# 9. GET /predictions
# --------------------------------------------------

@app.get("/predictions")
def prediction_history(
    limit: int = Query(default=10, ge=1, le=100)
):

    try:

        predictions = get_recent_predictions(limit)

        return {
            "total": len(predictions),
            "predictions": predictions
        }

    except Exception:
        logger.exception("Could not retrieve prediction history")

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve prediction history."
        )
