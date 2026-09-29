"""Reusable analysis functions for the bank loan analysis project."""

import calendar
import re
from collections.abc import Callable

import pandas as pd

MONTH_NAMES = {month: calendar.month_abbr[month] for month in range(1, 13)}
DataFrameTransformer = Callable[[pd.DataFrame, str, str], pd.DataFrame]


def _require_columns(df: pd.DataFrame, required_columns: list[str]) -> None:
    """Validate that the input DataFrame contains the required columns."""
    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        missing = ", ".join(missing_columns)
        raise ValueError(f"Missing required columns: {missing}")


def _sort_descending(df: pd.DataFrame, value_column: str) -> pd.DataFrame:
    """Sort a DataFrame by the value column in descending order."""
    return df.sort_values(value_column, ascending=False).reset_index(drop=True)


def _format_month_output(
    df: pd.DataFrame,
    group_column: str,
    value_column: str,
) -> pd.DataFrame:
    """Sort monthly output in calendar order and replace numbers with month names."""
    result = df.dropna(subset=[group_column]).copy()
    result[group_column] = result[group_column].astype(int)
    result = result[result[group_column].between(1, 12)]
    result = result.sort_values(group_column).reset_index(drop=True)
    result[group_column] = result[group_column].map(MONTH_NAMES)
    return result[[group_column, value_column]]


def _sort_term(
    df: pd.DataFrame,
    group_column: str,
    value_column: str,
) -> pd.DataFrame:
    """Sort term labels numerically, for example 36 months before 60 months."""
    result = df.copy()
    result["_sort_key"] = (
        result[group_column]
        .astype(str)
        .str.extract(r"(\d+)", expand=False)
        .astype(float)
    )
    result = result.sort_values(["_sort_key", group_column]).drop(columns="_sort_key")
    return result[[group_column, value_column]].reset_index(drop=True)


def _emp_length_sort_value(value: object) -> float:
    """Return a numeric sort value for employee-length labels."""
    if pd.isna(value):
        return float("inf")

    text = str(value).strip().lower()
    if text.startswith("<"):
        return 0
    if text.startswith("10+"):
        return 10

    match = re.search(r"\d+", text)
    if match:
        return float(match.group())

    return float("inf")


def _sort_emp_length(
    df: pd.DataFrame,
    group_column: str,
    value_column: str,
) -> pd.DataFrame:
    """Sort employee-length values logically instead of alphabetically."""
    result = df.copy()
    result["_sort_key"] = result[group_column].map(_emp_length_sort_value)
    result = result.sort_values(["_sort_key", group_column]).drop(columns="_sort_key")
    return result[[group_column, value_column]].reset_index(drop=True)


def _aggregate_metric(
    df: pd.DataFrame,
    group_column: str,
    output_column: str,
    value_column: str | None = None,
    agg: str = "sum",
    formatter: DataFrameTransformer | None = None,
) -> pd.DataFrame:
    """Aggregate a metric by one grouping column."""
    required_columns = [group_column] if value_column is None else [group_column, value_column]
    _require_columns(df, required_columns)

    if agg == "count":
        result = df.groupby(group_column, dropna=False).size().reset_index(name=output_column)
    elif agg in {"sum", "mean"} and value_column is not None:
        result = (
            df.groupby(group_column, dropna=False)[value_column]
            .agg(agg)
            .reset_index(name=output_column)
        )
    else:
        raise ValueError(f"Unsupported aggregation: {agg}")

    if formatter is not None:
        return formatter(result, group_column, output_column)

    return _sort_descending(result, output_column)


def total_funded_amount_by_month(df: pd.DataFrame) -> pd.DataFrame:
    """Return total funded amount by month."""
    return _aggregate_metric(
        df,
        "month",
        "total_funded_amount",
        value_column="loan_amount",
        formatter=_format_month_output,
    )


def total_received_amount_by_month(df: pd.DataFrame) -> pd.DataFrame:
    """Return total received amount by month."""
    return _aggregate_metric(
        df,
        "month",
        "total_received_amount",
        value_column="total_payment",
        formatter=_format_month_output,
    )


def total_loan_applications_by_month(df: pd.DataFrame) -> pd.DataFrame:
    """Return total loan applications by month."""
    return _aggregate_metric(
        df,
        "month",
        "total_loan_applications",
        agg="count",
        formatter=_format_month_output,
    )


def total_funded_amount_by_state(df: pd.DataFrame) -> pd.DataFrame:
    """Return total funded amount by state."""
    return _aggregate_metric(
        df,
        "address_state",
        "total_funded_amount",
        value_column="loan_amount",
    )


def total_received_amount_by_state(df: pd.DataFrame) -> pd.DataFrame:
    """Return total received amount by state."""
    return _aggregate_metric(
        df,
        "address_state",
        "total_received_amount",
        value_column="total_payment",
    )


def total_funded_amount_by_term(df: pd.DataFrame) -> pd.DataFrame:
    """Return total funded amount by term."""
    return _aggregate_metric(
        df,
        "term",
        "total_funded_amount",
        value_column="loan_amount",
        formatter=_sort_term,
    )


def total_received_amount_by_term(df: pd.DataFrame) -> pd.DataFrame:
    """Return total received amount by term."""
    return _aggregate_metric(
        df,
        "term",
        "total_received_amount",
        value_column="total_payment",
        formatter=_sort_term,
    )


def total_funded_amount_by_emp_length(df: pd.DataFrame) -> pd.DataFrame:
    """Return total funded amount by employee length."""
    return _aggregate_metric(
        df,
        "emp_length",
        "total_funded_amount",
        value_column="loan_amount",
        formatter=_sort_emp_length,
    )


def total_received_amount_by_emp_length(df: pd.DataFrame) -> pd.DataFrame:
    """Return total received amount by employee length."""
    return _aggregate_metric(
        df,
        "emp_length",
        "total_received_amount",
        value_column="total_payment",
        formatter=_sort_emp_length,
    )


def total_funded_amount_by_purpose(df: pd.DataFrame) -> pd.DataFrame:
    """Return total funded amount by loan purpose."""
    return _aggregate_metric(
        df,
        "purpose",
        "total_funded_amount",
        value_column="loan_amount",
    )


def total_received_amount_by_purpose(df: pd.DataFrame) -> pd.DataFrame:
    """Return total received amount by loan purpose."""
    return _aggregate_metric(
        df,
        "purpose",
        "total_received_amount",
        value_column="total_payment",
    )


def avg_loan_by_purpose(df: pd.DataFrame) -> pd.DataFrame:
    """Return average loan amount by loan purpose."""
    return _aggregate_metric(
        df,
        "purpose",
        "avg_loan_amount",
        value_column="loan_amount",
        agg="mean",
    )


def total_funded_amount_by_home_ownership(df: pd.DataFrame) -> pd.DataFrame:
    """Return total funded amount by home-ownership category."""
    return _aggregate_metric(
        df,
        "home_ownership",
        "total_funded_amount",
        value_column="loan_amount",
    )


def total_received_amount_by_home_ownership(df: pd.DataFrame) -> pd.DataFrame:
    """Return total received amount by home-ownership category."""
    return _aggregate_metric(
        df,
        "home_ownership",
        "total_received_amount",
        value_column="total_payment",
    )


def loan_status_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """Return the number of records for each loan status."""
    return _aggregate_metric(df, "loan_status", "loan_count", agg="count")
