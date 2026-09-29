# Data dictionary

The raw CSV contains 38,576 loan records and 24 columns. All `issue_date` values in the supplied file are from 2021. The repository does not include a source URL or dataset license, so those details should be added if the original source is known.

| Column | Description |
| --- | --- |
| `id` | Loan record identifier. |
| `address_state` | Borrower state code. |
| `application_type` | Application type recorded for the loan. |
| `emp_length` | Borrower employment-length category. |
| `emp_title` | Borrower employment title. This is the only raw column with missing values in the supplied file. |
| `grade` | Loan grade category. |
| `home_ownership` | Home-ownership category. |
| `issue_date` | Loan issue date. |
| `last_credit_pull_date` | Date of the last recorded credit pull. |
| `last_payment_date` | Date of the last recorded payment. |
| `loan_status` | Recorded loan status, such as Fully Paid, Charged Off, or Current. |
| `next_payment_date` | Next payment date when present in the source data. |
| `member_id` | Member identifier. |
| `purpose` | Recorded purpose of the loan. |
| `sub_grade` | Loan sub-grade category. |
| `term` | Loan term category. |
| `verification_status` | Income/source verification status. |
| `annual_income` | Recorded annual income. |
| `dti` | Debt-to-income value. |
| `installment` | Scheduled installment amount. |
| `int_rate` | Interest-rate value in the source file. |
| `loan_amount` | Funded loan amount used in the portfolio aggregations. |
| `total_acc` | Total account count recorded for the borrower. |
| `total_payment` | Total payment amount used in received-amount aggregations. |

## Cleaning used by the pipeline

- Exact duplicate rows are removed.
- Known date columns are parsed with invalid values converted to missing dates.
- `month` is derived from `issue_date` for monthly summaries.
- Missing numeric values are filled with the median of the corresponding column when a median is available.
- Missing text values are labeled `Unknown` rather than copied from another borrower category.

The supplied raw file contains no duplicate rows. It contains 1,438 missing values, all in `emp_title`.
