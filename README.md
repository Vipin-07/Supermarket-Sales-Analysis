# Supermarket Sales Analysis — Data Analytics with AI

**Internship:** AICTE | IBM SkillsBuild Data Analytics with AI Internship Program 2026
**Organization:** BharatCares (in collaboration with IBM)
**Focus Topic:** Data Analytics with AI — Foundation to Implementation
**Deliverable:** Masterclass 4 project — "Supermarket Sales Analysis"

## Project Overview

This project analyzes supermarket transaction data to uncover sales trends,
customer behaviour, and business insights, then applies two AI/ML techniques
on top of the analysis:

1. **Sales Prediction** — a Linear Regression model that predicts transaction
   value from price, quantity, time, branch, product line, and customer type.
2. **Customer Segmentation** — K-Means clustering that groups customers into
   Budget / Regular / High-Value segments based on spend, quantity, and rating.

## Folder Structure

```
Supermarket_Sales_Analysis_DA_Project/
├── data/
│   ├── supermarket_sales.csv          # raw generated dataset (1000 transactions)
│   └── supermarket_sales_clean.csv    # cleaned dataset (after src/eda_analysis.py)
├── src/
│   ├── generate_data.py               # creates the dataset
│   ├── eda_analysis.py                # cleaning + exploratory data analysis
│   ├── ai_insights.py                 # regression + clustering models
│   └── build_notebook.py              # (dev-only) builds the notebook programmatically
├── notebooks/
│   └── Supermarket_Sales_Analysis.ipynb   # full pipeline, already executed with outputs
├── outputs/
│   ├── charts/                        # 9 PNG charts from EDA + AI insights
│   ├── summary_stats.csv
│   ├── model_metrics.txt              # regression + clustering results
│   └── customer_segments.csv
├── report/
│   └── Supermarket_Sales_Analysis_Report.pdf   # written project report
├── requirements.txt
└── README.md
```

## How to Run

```bash
pip install -r requirements.txt

python src/generate_data.py      # creates data/supermarket_sales.csv
python src/eda_analysis.py       # cleans data, produces charts 01–07
python src/ai_insights.py        # produces charts 08–09, model_metrics.txt

# Or just open and re-run the full notebook:
jupyter notebook notebooks/Supermarket_Sales_Analysis.ipynb
```

The notebook in `notebooks/` is already executed, so you can open it and see
every chart and result without re-running anything.

## Key Results

- Regression model: **R² ≈ 0.89**, MAE ≈ ₹54 — price and quantity are the
  strongest predictors of transaction value.
- Three customer segments identified: **Budget, Regular, High-Value**, with
  High-Value customers spending over 3x the Budget segment on average.
- **Branch B (Mumbai)** leads in total sales; **evening hours** are peak
  shopping time; **Member** customers outspend Normal customers.

Full findings and recommendations are in `report/Supermarket_Sales_Analysis_Report.pdf`
and in Section 5 of the notebook.

## Note on the Dataset

The dataset is synthetically generated (`src/generate_data.py`, seeded for
reproducibility) to resemble a realistic multi-branch supermarket sales log,
since the original workbook dataset from the internship wasn't available in
this workspace. Swap in the actual `Supermarket Sales Analysis DA project`
dataset from the course Drive link and re-run the same scripts/notebook if
you'd like the analysis on the official data instead — the pipeline is
written generically (same column names) to make that a drop-in replacement.
