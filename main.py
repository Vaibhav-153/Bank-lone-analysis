"""Run the full bank loan analysis pipeline."""

from pathlib import Path
from typing import Callable

import pandas as pd

from config.config import CHARTS_DIR, PROCESSED_DATA_DIR, RAW_LOAN_DATA_FILE, REPORTS_DIR
from src.analysis import (
    avg_loan_by_purpose,
    loan_status_distribution,
    total_funded_amount_by_emp_length,
    total_funded_amount_by_home_ownership,
    total_funded_amount_by_month,
    total_funded_amount_by_purpose,
    total_funded_amount_by_state,
    total_funded_amount_by_term,
    total_loan_applications_by_month,
    total_received_amount_by_emp_length,
    total_received_amount_by_home_ownership,
    total_received_amount_by_month,
    total_received_amount_by_purpose,
    total_received_amount_by_state,
    total_received_amount_by_term,
)
from src.data_loader import load_data
from src.preprocessing import clean_data
from src.visualization import plot_bar, plot_pie


CLEANED_DATA_FILE = PROCESSED_DATA_DIR / "cleaned_bank_loan_data.csv"
LEGACY_OUTPUTS = [
    CHARTS_DIR / "total_loan_by_state.png",
    REPORTS_DIR / "total_loan_by_state.csv",
]
AnalysisFunction = Callable[[pd.DataFrame], pd.DataFrame]

ANALYSIS_FUNCTIONS: dict[tuple[str, str], AnalysisFunction] = {
    ("month", "loan_amount"): total_funded_amount_by_month,
    ("month", "total_payment"): total_received_amount_by_month,
    ("month", "application_count"): total_loan_applications_by_month,
    ("address_state", "loan_amount"): total_funded_amount_by_state,
    ("address_state", "total_payment"): total_received_amount_by_state,
    ("term", "loan_amount"): total_funded_amount_by_term,
    ("term", "total_payment"): total_received_amount_by_term,
    ("emp_length", "loan_amount"): total_funded_amount_by_emp_length,
    ("emp_length", "total_payment"): total_received_amount_by_emp_length,
    ("purpose", "loan_amount"): total_funded_amount_by_purpose,
    ("purpose", "total_payment"): total_received_amount_by_purpose,
    ("purpose", "avg_loan_amount"): avg_loan_by_purpose,
    ("home_ownership", "loan_amount"): total_funded_amount_by_home_ownership,
    ("home_ownership", "total_payment"): total_received_amount_by_home_ownership,
    ("loan_status", "count"): loan_status_distribution,
}

charts_config = [
    {
        "key": "monthly_funded_amount",
        "column": "month",
        "metric": "loan_amount",
        "report_filename": "monthly_funded_amount.csv",
        "chart_type": "bar",
        "chart_filename": "01_Total_Funded_Amount_by_Month.png",
        "title": "Total Funded Amount by Month",
        "xlabel": "Month",
        "ylabel": "Total Funded Amount",
    },
    {
        "key": "monthly_received_amount",
        "column": "month",
        "metric": "total_payment",
        "report_filename": "monthly_received_amount.csv",
        "chart_type": "bar",
        "chart_filename": "02_Total_Received_Amount_by_Month.png",
        "title": "Total Received Amount by Month",
        "xlabel": "Month",
        "ylabel": "Total Received Amount",
    },
    {
        "key": "monthly_loan_applications",
        "column": "month",
        "metric": "application_count",
        "report_filename": "monthly_loan_applications.csv",
        "chart_type": "bar",
        "chart_filename": "03_Total_Loan_Application_by_Month.png",
        "title": "Total Loan Applications by Month",
        "xlabel": "Month",
        "ylabel": "Total Loan Applications",
    },
    {
        "key": "state_funded_amount",
        "column": "address_state",
        "metric": "loan_amount",
        "report_filename": "state_funded_amount.csv",
        "chart_type": "bar",
        "chart_filename": "04_Total_Funded_Amount_by_State.png",
        "title": "Total Funded Amount by State",
        "xlabel": "State",
        "ylabel": "Total Funded Amount",
    },
    {
        "key": "state_received_amount",
        "column": "address_state",
        "metric": "total_payment",
        "report_filename": "state_received_amount.csv",
        "chart_type": "bar",
        "chart_filename": "05_Total_Amount_Received_by_State.png",
        "title": "Total Received Amount by State",
        "xlabel": "State",
        "ylabel": "Total Received Amount",
    },
    {
        "key": "term_funded_amount",
        "column": "term",
        "metric": "loan_amount",
        "report_filename": "term_funded_amount.csv",
        "chart_type": "bar",
        "chart_filename": "06_Total_Funded_Amount_by_Term.png",
        "title": "Total Funded Amount by Term",
        "xlabel": "Term",
        "ylabel": "Total Funded Amount",
    },
    {
        "key": "term_received_amount",
        "column": "term",
        "metric": "total_payment",
        "report_filename": "term_received_amount.csv",
        "chart_type": "bar",
        "chart_filename": "07_Total_Amount_Received_by_Term.png",
        "title": "Total Received Amount by Term",
        "xlabel": "Term",
        "ylabel": "Total Received Amount",
    },
    {
        "key": "emp_length_funded_amount",
        "column": "emp_length",
        "metric": "loan_amount",
        "report_filename": "emp_length_funded_amount.csv",
        "chart_type": "bar",
        "chart_filename": "08_Total_Funded_Amount_by_Employee_Length.png",
        "title": "Total Funded Amount by Employee Length",
        "xlabel": "Employee Length",
        "ylabel": "Total Funded Amount",
    },
    {
        "key": "emp_length_received_amount",
        "column": "emp_length",
        "metric": "total_payment",
        "report_filename": "emp_length_received_amount.csv",
        "chart_type": "bar",
        "chart_filename": "09_Total_Amount_Received_by_Employee_Length.png",
        "title": "Total Received Amount by Employee Length",
        "xlabel": "Employee Length",
        "ylabel": "Total Received Amount",
    },
    {
        "key": "purpose_funded_amount",
        "column": "purpose",
        "metric": "loan_amount",
        "report_filename": "purpose_funded_amount.csv",
        "chart_type": "bar",
        "chart_filename": "10_Total_Funded_Amount_by_Loan_Purpose.png",
        "title": "Total Funded Amount by Loan Purpose",
        "xlabel": "Loan Purpose",
        "ylabel": "Total Funded Amount",
    },
    {
        "key": "purpose_received_amount",
        "column": "purpose",
        "metric": "total_payment",
        "report_filename": "purpose_received_amount.csv",
        "chart_type": "bar",
        "chart_filename": "11_Total_Amount_Received_by_Loan_Purpose.png",
        "title": "Total Received Amount by Loan Purpose",
        "xlabel": "Loan Purpose",
        "ylabel": "Total Received Amount",
    },
    {
        "key": "purpose_avg_loan_amount",
        "column": "purpose",
        "metric": "avg_loan_amount",
        "report_filename": "avg_loan_by_purpose.csv",
        "chart_type": "bar",
        "chart_filename": "avg_loan_by_purpose.png",
        "title": "Average Loan Amount by Purpose",
        "xlabel": "Loan Purpose",
        "ylabel": "Average Loan Amount",
    },
    {
        "key": "home_ownership_funded_amount",
        "column": "home_ownership",
        "metric": "loan_amount",
        "report_filename": "home_ownership_funded_amount.csv",
        "chart_type": "bar",
        "chart_filename": "12_Total_Funded_Amount_by_Home_Ownership.png",
        "title": "Total Funded Amount by Home Ownership",
        "xlabel": "Home Ownership",
        "ylabel": "Total Funded Amount",
    },
    {
        "key": "home_ownership_received_amount",
        "column": "home_ownership",
        "metric": "total_payment",
        "report_filename": "home_ownership_received_amount.csv",
        "chart_type": "bar",
        "chart_filename": "13_Total_Amount_Received_by_Home_Ownership.png",
        "title": "Total Received Amount by Home Ownership",
        "xlabel": "Home Ownership",
        "ylabel": "Total Received Amount",
    },
    {
        "key": "loan_status_distribution",
        "column": "loan_status",
        "metric": "count",
        "report_filename": "loan_status_distribution.csv",
        "chart_type": "pie",
        "chart_filename": "loan_status_distribution.png",
        "title": "Loan Status Distribution",
        "xlabel": "",
        "ylabel": "",
    },
]


def ensure_output_directories() -> None:
    """Create output directories required by the pipeline."""
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)


def cleanup_legacy_outputs() -> None:
    """Remove outdated duplicate outputs from earlier pipeline versions."""
    for path in LEGACY_OUTPUTS:
        if path.exists():
            path.unlink()


def save_dataframe(df: pd.DataFrame, path: Path) -> None:
    """Save a DataFrame to a CSV file."""
    df.to_csv(path, index=False)


def get_analysis_function(config: dict) -> AnalysisFunction:
    """Return the configured analysis function for a chart definition."""
    analysis_key = (config["column"], config["metric"])
    if analysis_key not in ANALYSIS_FUNCTIONS:
        raise KeyError(f"No analysis function configured for: {analysis_key}")
    return ANALYSIS_FUNCTIONS[analysis_key]


def build_analysis_outputs(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Run configured analyses once and return the outputs keyed by chart name."""
    outputs: dict[str, pd.DataFrame] = {}

    for config in charts_config:
        analysis_function = get_analysis_function(config)
        outputs[config["key"]] = analysis_function(df)

    return outputs


def save_reports(outputs: dict[str, pd.DataFrame]) -> None:
    """Save all processed analysis outputs to CSV files using the shared config."""
    for config in charts_config:
        save_dataframe(outputs[config["key"]], REPORTS_DIR / config["report_filename"])


def generate_charts(outputs: dict[str, pd.DataFrame]) -> None:
    """Generate every configured chart exactly once."""
    for config in charts_config:
        save_path = CHARTS_DIR / config["chart_filename"]
        data = outputs[config["key"]]

        if config["chart_type"] == "bar":
            plot_bar(data, config["title"], config["xlabel"], config["ylabel"], save_path)
        elif config["chart_type"] == "pie":
            plot_pie(data, config["title"], save_path)
        else:
            raise ValueError(f"Unsupported chart type: {config['chart_type']}")


def main() -> None:
    """Execute the full data pipeline from load to visualization."""
    ensure_output_directories()
    cleanup_legacy_outputs()

    raw_df = load_data(RAW_LOAN_DATA_FILE)
    cleaned_df = clean_data(raw_df)
    save_dataframe(cleaned_df, CLEANED_DATA_FILE)

    analysis_outputs = build_analysis_outputs(cleaned_df)
    save_reports(analysis_outputs)
    generate_charts(analysis_outputs)

    print("Pipeline completed successfully.")
    print(f"Cleaned data saved to: {CLEANED_DATA_FILE}")
    print(f"Reports saved to: {REPORTS_DIR}")
    print(f"Charts saved to: {CHARTS_DIR}")


if __name__ == "__main__":
    main()
