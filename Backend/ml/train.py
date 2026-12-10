
import pandas as pd
import numpy as np
import joblib
import json

from pathlib import Path
from datetime import datetime, timezone

from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier


# 1. Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_ROOT / "Data" / "churn_train.csv"

MODEL_DIR = PROJECT_ROOT / "Backend" / "ml" / "models"
MODEL_PATH = MODEL_DIR / "churn_model.joblib"
INFO_PATH = MODEL_DIR / "model_info.json"


# 2. Load and clean dataset
from preprocessing import clean_data

df = pd.read_csv(DATA_PATH)
df = clean_data(df)

X = df.drop(columns=["churned"])
y = df["churned"]


# 3. Identify column types
numeric_columns = X.select_dtypes(include=["number"]).columns.tolist()

categorical_columns = [
    col for col in X.columns
    if col not in numeric_columns
]


# 4. Create preprocessing pipeline
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_columns),
    ("categorical", categorical_pipeline, categorical_columns)
])


# 5. Define models
models = {
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42
    )
}



# 6. Define top 20% evaluation metrics

def precision_at_20(estimator, X, y_true):

    # Get churn probabilities
    y_scores = estimator.predict_proba(X)[:, 1]

    # Select top 20% riskiest customers
    count = max(1, int(np.ceil(len(y_true) * 0.20)))
    top_indices = np.argsort(y_scores)[-count:]

    # Calculate precision
    actual_churners = np.array(y_true)[top_indices]

    return np.mean(actual_churners)


def recall_at_20(estimator, X, y_true):

    # Get churn probabilities
    y_scores = estimator.predict_proba(X)[:, 1]

    # Select top 20% riskiest customers
    count = max(1, int(np.ceil(len(y_true) * 0.20)))
    top_indices = np.argsort(y_scores)[-count:]

    # Count actual churners
    actual_churners = np.array(y_true)[top_indices]
    total_churners = np.sum(y_true)

    if total_churners == 0:
        return 0.0

    return np.sum(actual_churners) / total_churners

# 7. Cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scoring = {
    "roc_auc": "roc_auc",
    "pr_auc": "average_precision",
    "precision_20": precision_at_20,
    "recall_20": recall_at_20
}

results = {}
best_model_name = None
best_score = -1
best_pipeline = None

for name, classifier in models.items():

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", classifier)
    ])

    scores = cross_validate(
        pipeline,
        X,
        y,
        cv=cv,
        scoring=scoring
    )

    metrics = {
        metric: round(float(scores["test_" + metric].mean()), 4)
        for metric in scoring
    }

    results[name] = metrics

    print("\nModel:", name)
    print("ROC-AUC:", metrics["roc_auc"])
    print("PR-AUC:", metrics["pr_auc"])
    print("Precision@20%:", metrics["precision_20"])
    print("Recall@20%:", metrics["recall_20"])

    if metrics["pr_auc"] > best_score:
        best_score = metrics["pr_auc"]
        best_model_name = name
        best_pipeline = pipeline


# 8. Train selected model on all available data
best_pipeline.fit(X, y)


# 9. Create model version
model_version = datetime.now(timezone.utc).strftime(
    "churn-%Y%m%d-%H%M%S"
)

training_date = datetime.now(timezone.utc).isoformat()


# 10. Save model artefact and metadata
MODEL_DIR.mkdir(parents=True, exist_ok=True)

joblib.dump(best_pipeline, MODEL_PATH)

model_info = {
    "model_version": model_version,
    "model_type": best_model_name,
    "training_date": training_date,
    "features": X.columns.tolist(),
    "validation_method": "5-fold Stratified Cross Validation",
    "random_seed": 42,
    "selection_metric": "PR-AUC",
    "validation_metrics": results[best_model_name]
}

with open(INFO_PATH, "w") as file:
    json.dump(model_info, file, indent=4)


# 11. Display final results
print("\n------------------------------")
print("BEST MODEL:", best_model_name)
print("MODEL VERSION:", model_version)
print("VALIDATION METRICS:", results[best_model_name])
print("MODEL SAVED:", MODEL_PATH)
print("MODEL INFO SAVED:", INFO_PATH)
print("------------------------------")
