# Customer Churn Prediction System

1. **Install:** `.\.venv\Scripts\python.exe -m pip install -r Backend/requirements.txt; if ($?) { npm --prefix Frontend install }`

2. **Backend:** `.\.venv\Scripts\python.exe -m uvicorn Backend.api.main:app --reload` — API Docs: http://127.0.0.1:8000/docs

3. **Frontend:** `npm --prefix Frontend run dev` — Web App: http://localhost:5173/

---

## Project Overview

The Customer Churn Prediction System is a machine learning application that predicts whether a customer is likely to leave a broadband service.

The system analyzes customer information such as contract type, tenure, monthly charges, support calls, and late payments to estimate churn probability.

It helps retention teams identify high-risk customers and prioritize them for retention activities.

## Key Features

- Customer churn prediction using machine learning.
- Comparison of Logistic Regression and Random Forest models.
- Data preprocessing and feature engineering.
- Churn probability and Yes/No prediction.
- Low, Medium, and High customer risk classification.
- FastAPI backend for model predictions.
- Automatic storage of prediction history using SQLite.
- React frontend for entering customer details.
- Dashboard table showing the latest 10 predictions.
- API endpoint for model retraining.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Backend | FastAPI |
| Frontend | React, Vite, JavaScript |
| Database | SQLite |
| Model Storage | Joblib |
| API Testing | Swagger UI |

## Machine Learning Workflow

1. Load and explore the customer churn dataset.
2. Identify missing values and data quality issues.
3. Clean and preprocess customer data.
4. Perform feature engineering.
5. Split and validate the data using stratified cross-validation.
6. Train Logistic Regression and Random Forest models.
7. Compare models using ROC-AUC, PR-AUC, Precision@20%, and Recall@20%.
8. Select the best-performing model.
9. Save the trained model for API predictions.

## Model Evaluation

The models were evaluated using 5-fold Stratified Cross-Validation.

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| ROC-AUC | 0.7155 | 0.6794 |
| PR-AUC | 0.5221 | 0.4245 |
| Precision@20% | 0.5221 | 0.4162 |
| Recall@20% | 0.4474 | 0.3568 |

**Selected Model: Logistic Regression**

Logistic Regression was selected based on its higher PR-AUC performance.

Precision@20% and Recall@20% help evaluate how effectively the model identifies customers in the highest-risk 20% group for retention outreach.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API and model status |
| POST | `/train` | Retrain the machine learning model |
| POST | `/predict` | Predict customer churn |
| GET | `/model/info` | Get model information and metrics |
| GET | `/predictions` | Retrieve prediction history |

API documentation is available through Swagger UI:

http://127.0.0.1:8000/docs

## Project Structure

```text
Project/
│
├── Backend/
│   ├── api/
│   │   ├── main.py
│   │   └── schemas.py
│   │
│   ├── database/
│   │   └── db.py
│   │
│   ├── services/
│   │   └── prediction_service.py
│   │
│   └── ml/
│       ├── Preprocessing.py
│       ├── train.py
│       └── models/
│           ├── churn_model.joblib
│           └── model_info.json
│
├── Data/
│   └── churn_train.csv
│
├── Frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── CustomerForm.jsx
│   │   │   ├── PredictionResult.jsx
│   │   │   └── PredictionHistory.jsx
│   │   │
│   │   ├── services/
│   │   │   └── api.js
│   │   │
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   └── package.json
│
├── .gitignore
└── README.md
```

## Frontend Workflow

1. Enter customer details in the React form.
2. Submit the details to the FastAPI prediction endpoint.
3. Receive the churn probability and prediction.
4. Display the risk classification.
5. Refresh and display the latest prediction history.

## Future Improvements

- Improve model performance with additional customer data.
- Add more advanced feature engineering.
- Implement model monitoring and performance tracking.
- Add visual analytics for customer churn patterns.
- Deploy the application to a cloud platform.

## Author

**Pratiksha Patil**

Customer Churn Prediction | Machine Learning | FastAPI | React