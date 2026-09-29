"""Preprocessing functions for the bank loan analysis project."""

import pandas as pd

DATE_COLUMNS = [
    "issue_date",
    "last_credit_pull_date",
    "last_payment_date",
    "next_payment_date",
]
REQUIRED_ANALYSIS_COLUMNS = {
    "address_state",
    "emp_length",
    "home_ownership",
    "issue_date",
    "loan_amount",
    "loan_status",
    "purpose",
    "term",
    "total_payment",
}


def _validate_required_columns(df: pd.DataFrame) -> None:
    missing = sorted(REQUIRED_ANALYSIS_COLUMNS.difference(df.columns))
    if missing:
        raise ValueError(f"Missing required analysis columns: {', '.join(missing)}")


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the loan dataset used by the analysis pipeline."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("clean_data expects a pandas DataFrame.")

    _validate_required_columns(df)
    cleaned_df = df.drop_duplicates().copy()

    for column in DATE_COLUMNS:
        if column in cleaned_df.columns:
            cleaned_df[column] = pd.to_datetime(
                cleaned_df[column],
                errors="coerce",
                dayfirst=True,
            )

    cleaned_df["month"] = cleaned_df["issue_date"].dt.month

    numeric_columns = cleaned_df.select_dtypes(include="number").columns
    for column in numeric_columns:
        if cleaned_df[column].isna().any():
            median = cleaned_df[column].median()
            if pd.notna(median):
                cleaned_df[column] = cleaned_df[column].fillna(median)

    text_columns = cleaned_df.select_dtypes(
        include=["object", "string", "category"]
    ).columns
    for column in text_columns:
        if cleaned_df[column].isna().any():
            cleaned_df[column] = cleaned_df[column].fillna("Unknown")

    return cleaned_df
