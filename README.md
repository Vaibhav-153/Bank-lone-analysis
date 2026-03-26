# Bank Loan Analysis

## Bank Loan Risk & Behavioral Analysis System
Bank Loan Analysis is an end-to-end Python analytics project that transforms raw lending data into cleaned datasets, management-ready summaries, and decision-support visualizations.

## Problem Statement
From a business perspective, banks need visibility into how their loan portfolio performs across geography, customer segments, loan terms, and repayment outcomes. Without a structured analysis workflow, it is difficult to answer practical questions such as:
- Which states contribute the most funded capital?
- Which borrower segments generate the strongest repayment flows?
- Which loan purposes drive larger ticket sizes?
- How healthy is the portfolio based on loan status distribution?

This project solves that problem by building a reproducible analysis pipeline that loads raw loan records, standardizes them, produces grouped business metrics, and exports charts that can be used in reporting or portfolio reviews.

## Objectives
- Clean and standardize raw bank loan data for analysis.
- Build reusable aggregation functions for monthly, state, term, employee length, purpose, home ownership, and loan status analysis.
- Generate business-facing charts automatically with a single pipeline run.
- Save processed outputs in a structured project layout that is easy to extend and maintain.
- Present insights in a recruiter-friendly project format that demonstrates both analytics and Python engineering skills.

## Tech Stack
- Python
- pandas
- matplotlib
- seaborn

## Project Architecture
```text
bank-loan-analysis/
|-- data/
|   |-- raw/
|   |   |-- bank_loan_data.csv
|   |-- processed/
|   |   |-- cleaned_bank_loan_data.csv
|
|-- notebooks/
|-- src/
|   |-- data_loader.py
|   |-- preprocessing.py
|   |-- analysis.py
|   |-- visualization.py
|
|-- outputs/
|   |-- charts/
|   |-- reports/
|
|-- config/
|   |-- config.py
|
|-- main.py
|-- requirements.txt
|-- README.md
```

## Data Pipeline Explanation
The project runs as a simple but production-style analytics pipeline:

1. `data_loader.py` reads the raw CSV from `data/raw/` using project-relative paths.
2. `preprocessing.py` removes duplicate rows, handles missing values, converts date fields, and derives the `month` column from `issue_date`.
3. `analysis.py` applies reusable grouped aggregations to calculate funded amount, received amount, loan application volume, average loan size, and loan status mix.
4. `visualization.py` renders standardized bar and pie charts and saves them into `outputs/charts/`.
5. `main.py` orchestrates the entire flow and exports both report tables and chart files automatically.

## Key Insights
The current outputs highlight several portfolio patterns:
- Loan funding and repayment volumes increase steadily through the year, with December showing the highest funded amount at `53,981,425` and the highest received amount at `58,074,380`.
- California is the largest funded market at `78,484,125`, followed by New York at `42,077,050` and Texas at `31,236,650`.
- Portfolio health is largely positive: `Fully Paid` accounts for `32,145` records, while `Charged Off` accounts for `5,333`.
- `Debt consolidation` is the dominant funding purpose with total funded amount of `232,459,675`, far ahead of other use cases.
- `small business` loans have the highest average loan amount at approximately `13,582.83`, indicating larger loan sizes in that segment.
- Home ownership segments are concentrated in `MORTGAGE` and `RENT`, which together account for the overwhelming majority of funded volume.

## How to Run
### 1. Install requirements
```powershell
pip install -r requirements.txt
```

### 2. Run the pipeline
```powershell
python main.py
```

### 3. Review outputs
After the run completes, you will find:
- Cleaned data in `data/processed/`
- Aggregated CSV reports in `outputs/reports/`
- Charts in `outputs/charts/`

## Output Section
The pipeline generates business-ready visuals across the following themes:
- Monthly analysis: funded amount, received amount, and application volume by month.
- State analysis: funded amount and received amount by state.
- Term analysis: funded amount and received amount by loan term.
- Employee length analysis: funded amount and received amount by borrower employment history.
- Loan purpose analysis: funded amount, received amount, and average loan amount by purpose.
- Home ownership analysis: funded amount and received amount by ownership type.
- Loan status analysis: portfolio distribution by loan status in pie-chart format.

Key chart files include:
- `outputs/charts/01_Total_Funded_Amount_by_Month.png`
- `outputs/charts/04_Total_Funded_Amount_by_State.png`
- `outputs/charts/10_Total_Funded_Amount_by_Loan_Purpose.png`
- `outputs/charts/avg_loan_by_purpose.png`
- `outputs/charts/loan_status_distribution.png`

## Future Improvements
- Add KPI dashboards for default rate, recovery rate, and month-over-month growth.
- Introduce unit tests for preprocessing, aggregation, and chart generation functions.
- Export summary outputs into Excel or PDF for stakeholder reporting.
- Add notebook-based exploratory analysis for deeper portfolio segmentation.
- Integrate the outputs into Power BI or Streamlit for interactive reporting.
