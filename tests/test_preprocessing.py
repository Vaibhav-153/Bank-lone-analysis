import pandas as pd
import pytest

from src.preprocessing import clean_data

BASE_ROW = {
    "address_state": "CA",
    "emp_length": "2 years",
    "home_ownership": "RENT",
    "issue_date": "15-01-2021",
    "loan_amount": 1000,
    "loan_status": "Fully Paid",
    "purpose": "credit card",
    "term": " 36 months",
    "total_payment": 1100,
}


def test_clean_data_derives_month_and_removes_duplicates() -> None:
    df = pd.DataFrame([BASE_ROW, BASE_ROW])

    result = clean_data(df)

    assert len(result) == 1
    assert result.loc[0, "month"] == 1


def test_clean_data_labels_missing_text_unknown() -> None:
    row = {**BASE_ROW, "emp_title": None}

    result = clean_data(pd.DataFrame([row]))

    assert result.loc[0, "emp_title"] == "Unknown"


def test_clean_data_requires_analysis_columns() -> None:
    with pytest.raises(ValueError, match="Missing required analysis columns"):
        clean_data(pd.DataFrame({"loan_amount": [1000]}))
