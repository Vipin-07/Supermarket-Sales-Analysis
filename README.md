# Supermarket Sales Analysis

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![Analysis CI](https://github.com/Vipin-07/Supermarket-Sales-Analysis/actions/workflows/analysis.yml/badge.svg)](https://github.com/Vipin-07/Supermarket-Sales-Analysis/actions/workflows/analysis.yml)

An end-to-end data analytics project by **Vipin Bhardwaj**, completed as part of the IBM SkillsBuild Data Analytics with AI internship, 2026. It demonstrates how to turn synthetic supermarket transaction records into reproducible insights, visualizations and a concise analytical report.

[View notebook](notebooks/Supermarket_Sales_Analysis.ipynb) · [Read project report (PDF)](report/Supermarket_Sales_Analysis_Report.pdf) · [Download source ZIP](https://github.com/Vipin-07/Supermarket-Sales-Analysis/archive/refs/heads/main.zip)

## Project at a glance

| Metric | Result |
|---|---:|
| Raw records | 1,002 |
| Cleaned, distinct invoices | 1,000 |
| Simulated sales | ₹315,081.86 |
| Top branch | Mumbai |
| Top product line | Food and Beverages |
| Highest sales hour | 14:00 |
| Transaction clusters | 3 |

The dataset is **synthetic**, generated with a fixed random seed for learning. These figures are not actual retailer performance.

## Visual results

| Sales by product line | Sales by branch |
|---|---|
| ![Sales by product line](outputs/charts/01_sales_by_product_line.png) | ![Sales by branch](outputs/charts/02_sales_by_branch.png) |
| **Sales by hour** | **Invoice-level segmentation** |
| ![Sales by hour](outputs/charts/04_sales_by_hour.png) | ![Transaction segments](outputs/charts/09_transaction_segments.png) |

[All nine charts](outputs/charts) · [Summary statistics](outputs/summary_stats.csv) · [Model metrics](outputs/metrics.json)

## Analysis workflow

1. Generate or load the synthetic dataset.
2. Remove duplicates, standardize labels, impute missing ratings and derive date features.
3. Explore sales by product, branch, month, hour and payment method.
4. Compare linear regression with an arithmetic baseline, and use K-means to group invoices by spend, quantity and rating.
5. Export a notebook, charts, metrics and an A4 report.

The regression uses a fixed held-out split (200 rows): **R² = 0.891**, **MAE = ₹54.43**. The arithmetic baseline has MAE of ₹0.00015 because simulated sales are derived from price × quantity × 1.05. This is a demonstration of regression and evaluation, not a forecasting model. The clusters represent transactions, not individual repeat customers.

## Run locally

Install [Python 3.12](https://www.python.org/downloads/). Clone the repository or download and extract the ZIP.

```bash
git clone https://github.com/Vipin-07/Supermarket-Sales-Analysis.git
cd Supermarket-Sales-Analysis
python -m venv .venv
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. On macOS or Linux, use `source .venv/bin/activate`. Then:

```bash
python -m pip install -r requirements.txt
python run_analysis.py
python -m unittest discover -s tests
```

To regenerate the original synthetic data, run `python run_analysis.py --regenerate-data`. Results are written to `outputs/`, `notebooks/` and `report/`. For interactive exploration install `requirements-notebook.txt` and run `jupyter notebook`.

## Repository structure

```text
.
├── data/                  # Raw and cleaned synthetic CSVs
├── src/                   # Data generation, EDA, ML, notebook and report
├── notebooks/             # Interactive Jupyter analysis
├── outputs/               # CSV, JSON, text metrics and nine charts
├── report/                # Five-page PDF report
├── tests/                 # Reproducibility checks
├── run_analysis.py        # Pipeline entry point
└── requirements.txt       # Pinned dependencies
```

## Tools

Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, SciPy, Jupyter and ReportLab.

## Next steps

Real-world validation would use consented transaction data, customer identifiers where appropriate, and time-based evaluation for forecasts. This project intentionally separates synthetic-data findings from real business claims.

## Contribute

Explore the notebook or [help document the synthetic dataset columns and units](https://github.com/Vipin-07/Supermarket-Sales-Analysis/issues/2).

[Contribution guide](CONTRIBUTING.md) · [Open issues](https://github.com/Vipin-07/Supermarket-Sales-Analysis/issues)

If this project has been useful to you, consider starring it on GitHub. Feedback and thoughtful contributions are welcome.

**Vipin Bhardwaj** · [GitHub](https://github.com/Vipin-07) · [Portfolio](https://vipin-07.github.io/Vipin-portfolio/)
