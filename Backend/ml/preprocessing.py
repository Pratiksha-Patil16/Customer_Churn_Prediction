
import pandas as pd
import numpy as np


def clean_data(df):

    # Step 1: Create a copy
    df = df.copy()

    # Step 2: Clean column names
    df.columns = df.columns.str.strip().str.lower()

    # Step 3: Remove unnecessary columns
    columns_to_drop = [
        "customer_id",
        "retention_call_outcome"
    ]

    df = df.drop(
        columns=columns_to_drop,
        errors="ignore"
    )

    # Step 4: Clean text columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = (
            df[col]
            .astype("string")
            .str.strip()
            .str.lower()
        )

        df[col] = df[col].replace("", np.nan)

    # Step 5: Handle missing internet service
    if "internet_service" in df.columns:
        df["internet_service"] = (
            df["internet_service"].fillna("none")
        )

    # Step 6: Convert target column
    if "churned" in df.columns:

        df["churned"] = df["churned"].map({
            "yes": 1,
            "y": 1,
            "no": 0,
            "n": 0,
            1: 1,
            0: 0
        })

        if df["churned"].isna().any():
            raise ValueError(
                "Target column contains missing or invalid values."
            )

        df["churned"] = df["churned"].astype(int)

    # Step 7: Convert numeric columns
    numeric_columns = [
        "senior_citizen",
        "tenure_months",
        "monthly_charges",
        "total_charges",
        "num_support_calls",
        "late_payments"
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

            df.loc[df[col] < 0, col] = np.nan

    if "tenure_months" in df.columns:

     median_tenure = df["tenure_months"].median()

    df["tenure_months"] = df["tenure_months"].fillna(
        median_tenure
    )

    # Step 8: Estimate missing monthly charges
    if {"total_charges", "tenure_months", "monthly_charges"}.issubset(df.columns):

        mask = (
            df["monthly_charges"].isna()
            & df["tenure_months"].gt(0)
        )

        df.loc[mask, "monthly_charges"] = (
            df.loc[mask, "total_charges"]
            / df.loc[mask, "tenure_months"]
        )

    # Step 9: Estimate missing total charges
    if {"total_charges", "tenure_months", "monthly_charges"}.issubset(df.columns):

        mask = (
            df["total_charges"].isna()
            & df["monthly_charges"].notna()
            & df["tenure_months"].notna()
        )

        df.loc[mask, "total_charges"] = (
            df.loc[mask, "monthly_charges"]
            * df.loc[mask, "tenure_months"]
        )

    # Step 10: Feature engineering
    if {"total_charges", "tenure_months"}.issubset(df.columns):

        df["avg_monthly_spend"] = (
            df["total_charges"]
            / df["tenure_months"].replace(0, np.nan)
        )

    if {"num_support_calls", "tenure_months"}.issubset(df.columns):

        df["calls_per_month"] = (
            df["num_support_calls"]
            / df["tenure_months"].replace(0, np.nan)
        )

    # Step 11: Create manual payment feature
    if "payment_method" in df.columns:

        df["is_manual_pay"] = (
            df["payment_method"]
            .isin(["cash", "upi"])
            .astype(int)
        )

    # Step 12: Reset index
    df = df.reset_index(drop=True)

    return df
