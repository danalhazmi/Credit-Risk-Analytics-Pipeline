# Credit Risk Analytics Pipeline

A Python-based data pipeline designed to automate credit risk analysis and support data-driven lending strategies. This project processes customer financial data, calculates key credit risk metrics, and generates publication-quality visualizations for portfolio risk management.

## Project Structure
- `credit_data.csv`: Source dataset containing historical customer financial profiles (income, loan amounts, credit scores, and loan status).
- `analysis.py`: Core Python execution script developed using modern data libraries.
- `README.md`: Professional technical documentation.

## Core Capabilities & Visualizations
The automation pipeline successfully computes custom risk indicators like the **Debt-to-Income (DTI) Ratio** and outputs standalone analytical charts into the project environment:

1. **Credit Score Distribution by Loan Status** (`credit_score_vs_status.png`): Highlights the clear operational variance in credit profiles between healthy and charged-off loans.
2. **Average Debt-to-Income Ratio by Loan Status** (`debt_to_income_vs_status.png`): Visually demonstrates how disproportionate debt loads directly correlate with portfolio default risk.

## Technologies Used
- **Python 3.12**
- **Pandas** (Data wrangling & feature engineering)
- **Matplotlib & Seaborn** (Advanced statistical visualization)