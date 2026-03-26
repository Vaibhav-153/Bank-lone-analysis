"""Preprocessing functions for the bank loan analysis project."""

import pandas as pd


DATE_COLUMNS = [
    "issue_date",
    "last_credit_pull_date",
    "last_payment_date",
    "next_payment_date",
]


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean a dataset by removing duplicates, handling missing values, and parsing date columns."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("clean_data expects a pandas DataFrame.")

    cleaned_df = df.copy()

    # Remove duplicate rows so each record is counted only once.
    cleaned_df = cleaned_df.drop_duplicates()

    # Convert known date columns only when they are present in the dataset.
    for column in DATE_COLUMNS:
        if column in cleaned_df.columns:
            cleaned_df[column] = pd.to_datetime(cleaned_df[column], errors="coerce", dayfirst=True)

    # Extract month from issue_date when available for monthly analysis.
    if "issue_date" in cleaned_df.columns:
        cleaned_df["month"] = cleaned_df["issue_date"].dt.month

    # Fill missing numeric values with the median of each column.
    numeric_columns = cleaned_df.select_dtypes(include="number").columns
    for column in numeric_columns:
        if cleaned_df[column].isna().any():
            cleaned_df[column] = cleaned_df[column].fillna(cleaned_df[column].median())

    # Fill missing text values with the most frequent value when available.
    text_columns = cleaned_df.select_dtypes(include=["object", "string", "category"]).columns
    for column in text_columns:
        if cleaned_df[column].isna().any():
            mode = cleaned_df[column].mode(dropna=True)
            fill_value = mode.iloc[0] if not mode.empty else "Unknown"
            cleaned_df[column] = cleaned_df[column].fillna(fill_value)

    return cleaned_df
