# Project Notes – Customer Churn Prediction

## 1. What I Found in the Data

- The dataset contains customer information such as gender, senior citizen status, tenure, contract type, internet service, monthly charges, total charges, support calls, late payments, payment method, and churn status.
- The target variable is `churned`, which indicates whether a customer has left the service.
- Missing values were found in `tenure_months` and `avg_monthly_spend` (5 missing values in each).
- Customer tenure, contract type, monthly charges, support calls, and late payments provide useful information for understanding churn patterns.

## 2. Key Decisions and Why

- Used **Logistic Regression** and **Random Forest** to compare model performance.
- Applied preprocessing to handle missing values and prepare numerical and categorical features.
- Used PR-AUC as an important evaluation metric because identifying customers likely to churn is the main objective.
- Selected Logistic Regression as the final model because it performed better than Random Forest on the evaluated metrics.
- Saved the trained model as `churn_model.joblib` for reuse in the prediction API.

## 3. Model Validation

Both models were evaluated using 5-fold cross-validation.

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| ROC-AUC | 0.7155 | 0.6794 |
| PR-AUC | 0.5221 | 0.4245 |
| Precision@20% | 0.5221 | 0.4162 |
| Recall@20% | 0.4474 | 0.3568 |

Logistic Regression performed better across the reported metrics. Precision@20% and Recall@20% were considered because a retention team may only be able to contact the top 20% of customers ranked by churn risk.

## 4. Assumptions

- The `churned` column is the target variable.
- Historical customer information is representative of the customers on whom predictions will be made.
- The input features available at prediction time are assumed to be known and valid.
- The top 20% of customers ranked by predicted churn probability are treated as the priority group for retention outreach.
- Model predictions indicate risk, not certainty that a customer will leave.

## 5. What I Would Do Next

- Test the model on additional and newer customer data.
- Improve feature engineering and explore additional useful customer behaviour features.
- Experiment with hyperparameter tuning and other classification algorithms.
- Monitor model performance after deployment and retrain when necessary.
- Improve the frontend with better visualizations and customer risk insights.
- Evaluate the business impact of retention campaigns using the model's predictions.