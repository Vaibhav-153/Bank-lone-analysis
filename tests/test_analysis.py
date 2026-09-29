import pandas as pd

from src.analysis import (
    loan_status_distribution,
    total_funded_amount_by_emp_length,
    total_funded_amount_by_month,
    total_funded_amount_by_term,
)


def test_months_are_returned_in_calendar_order() -> None:
    df = pd.DataFrame(
        {
            "month": [12, 1, 2],
            "loan_amount": [300, 100, 200],
        }
    )

    result = total_funded_amount_by_month(df)

    assert result["month"].tolist() == ["Jan", "Feb", "Dec"]


def test_terms_are_sorted_by_duration() -> None:
    df = pd.DataFrame(
        {
            "term": [" 60 months", " 36 months"],
            "loan_amount": [500, 100],
        }
    )

    result = total_funded_amount_by_term(df)

    assert result["term"].tolist() == [" 36 months", " 60 months"]


def test_employee_length_is_sorted_logically() -> None:
    df = pd.DataFrame(
        {
            "emp_length": ["10+ years", "2 years", "< 1 year", "1 year"],
            "loan_amount": [400, 300, 100, 200],
        }
    )

    result = total_funded_amount_by_emp_length(df)

    assert result["emp_length"].tolist() == [
        "< 1 year",
        "1 year",
        "2 years",
        "10+ years",
    ]


def test_loan_status_distribution_counts_rows() -> None:
    df = pd.DataFrame({"loan_status": ["Fully Paid", "Fully Paid", "Current"]})

    result = loan_status_distribution(df)

    counts = dict(zip(result["loan_status"], result["loan_count"], strict=True))
    assert counts == {"Fully Paid": 2, "Current": 1}
