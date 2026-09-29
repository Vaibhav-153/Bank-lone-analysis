# Bank Loan Analysis

A Python data-analysis project that cleans a bank-loan dataset, calculates portfolio summaries, and exports reusable CSV reports and charts.

## What it does

The pipeline answers practical questions about the supplied loan portfolio, including:

- how funded and received amounts vary by month;
- which states account for the largest funded amounts;
- how 36-month and 60-month loans compare;
- how funding varies across employment-length and home-ownership groups;
- which loan purposes account for the most funding;
- how loan records are distributed across the recorded loan statuses.

The project is intentionally simple: pandas handles cleaning and aggregation, while matplotlib/seaborn generate the charts.

## Dataset

The supplied raw CSV contains **38,576 rows and 24 columns**. All issue dates in the file are from **2021**. The raw data has no duplicate rows and has **1,438 missing values**, all in `emp_title`.

The repository does not currently identify the original dataset URL or its license. If that information is available, it should be added here rather than guessed.

See [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md) for the column list and cleaning rules.

## Project structure

```text
bank-loan-analysis/
├── config/
│   └── config.py
├── data/
│   ├── raw/
│   │   └── bank_loan_data.csv
│   └── processed/
├── docs/
│   └── DATA_DICTIONARY.md
├── outputs/
│   ├── charts/
│   └── reports/
├── src/
│   ├── analysis.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   └── visualization.py
├── tests/
├── main.py
├── requirements.txt
└── requirements-dev.txt
```

## How the pipeline works

1. `src/data_loader.py` loads the raw CSV and falls back to common encodings when UTF-8 is not valid.
2. `src/preprocessing.py` validates required columns, parses dates, removes exact duplicates, derives the issue month, and handles missing values.
3. `src/analysis.py` calculates grouped summaries for month, state, term, employment length, purpose, home ownership, and loan status.
4. `src/visualization.py` creates the bar and pie charts.
5. `main.py` writes the cleaned dataset, report CSV files, and chart images.

## Verified results

The following values were reproduced from the supplied raw CSV by running the pipeline:

- December has the highest monthly funded amount: **53,981,425**.
- December also has the highest monthly received amount: **58,074,380**.
- California has the largest funded amount by state: **78,484,125**.
- The recorded status counts are **32,145 Fully Paid**, **5,333 Charged Off**, and **1,098 Current**.
- Debt consolidation has the largest funded amount by purpose: **232,459,675**.
- Small-business loans have the highest average loan amount by purpose: approximately **13,582.83**.
- Mortgage and rent are the two largest home-ownership categories by funded amount.

These are descriptive summaries of this dataset, not credit-risk recommendations or conclusions about a broader lending population.

## Sample outputs

### Monthly funded amount

![Total funded amount by month](outputs/charts/01_Total_Funded_Amount_by_Month.png)

### Loan status distribution

![Loan status distribution](outputs/charts/loan_status_distribution.png)

## Run the analysis

Create an environment and install the project dependencies:

```bash
pip install -r requirements.txt
```

Run the complete pipeline:

```bash
python main.py
```

The pipeline recreates:

```text
data/processed/cleaned_bank_loan_data.csv
outputs/reports/*.csv
outputs/charts/*.png
```

## Tests and linting

Development tools are listed in `requirements-dev.txt`:

```bash
pip install -r requirements-dev.txt
python -m pytest -q
ruff check .
```

The tests cover CSV loading, preprocessing, required-column validation, chronological month ordering, term ordering, employment-length ordering, and loan-status aggregation.

## Limitations

- The repository does not document the original dataset source or license.
- The supplied dataset covers issue dates from 2021 only, so the monthly pattern should not be treated as a multi-year trend.
- The analysis is descriptive. It does not estimate probability of default or make lending decisions.
- Missing `emp_title` values are labeled `Unknown`; that field is not used in the current portfolio summaries.
- The charts and report CSV files are generated outputs and should be reproduced after changing the data or analysis code.
