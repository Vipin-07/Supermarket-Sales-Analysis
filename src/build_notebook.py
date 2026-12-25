"""Write a readable Jupyter notebook from the same canonical pipeline."""
from paths import NOTEBOOKS, ROOT, DATA, OUTPUTS
import json
import pandas as pd

clean = pd.read_csv(DATA / "supermarket_sales_clean.csv")
metrics = json.loads((OUTPUTS / "metrics.json").read_text())
total = clean.sales.sum()
branch = clean.groupby("branch").sales.sum().idxmax()
product = clean.groupby("product_line").sales.sum().idxmax()
hour = int(clean.groupby("hour").sales.sum().idxmax())
median = clean.groupby("customer_type").sales.median()

cells = []
def md(text):
    cells.append({"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)})
def code(text):
    cells.append({"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": text.splitlines(keepends=True)})
md("""# Supermarket Sales Analysis
**IBM SkillsBuild Data Analytics with AI Internship, 2026** · Vipin Bhardwaj

This notebook explores the same reproducible, synthetic-data pipeline as the source scripts. The data is generated for practice, not collected from an actual retailer.""")
code("""from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from IPython.display import display, Image

root = Path.cwd()
if not (root / 'data').exists():
    root = root.parent
assert (root / 'data/supermarket_sales.csv').exists()
raw = pd.read_csv(root / 'data/supermarket_sales.csv')
raw.head()""")
md("## 1. Clean the records\nRemove duplicates, standardize gender labels, fill missing ratings with the median, and derive date attributes.")
code("""df = raw.drop_duplicates().copy()
df['gender'] = df['gender'].str.title()
df['rating'] = df['rating'].fillna(df['rating'].median())
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month_name()
df['weekday'] = df['date'].dt.day_name()
print('Raw:', raw.shape, 'Clean:', df.shape)
df.describe()""")
md("## 2. Exploratory analysis\nThe following totals are calculated from the synthetic transactions.")
code("""display(df.groupby('branch')['sales'].sum().sort_values(ascending=False).to_frame('total_sales_inr'))
display(df.groupby('product_line')['sales'].sum().sort_values(ascending=False).to_frame('total_sales_inr'))
display(df.groupby('customer_type')['sales'].median().to_frame('median_sales_inr'))
display(df.groupby('hour')['sales'].sum().sort_values(ascending=False).head())
""")
code("""for name in ['01_sales_by_product_line.png','02_sales_by_branch.png','03_monthly_sales_trend.png','04_sales_by_hour.png','05_customer_type_spending.png','06_payment_method_share.png','07_correlation_heatmap.png']:
    display(Image(filename=str(root / 'outputs/charts' / name)))
""")
md("## 3. Regression and transaction clustering\nThe pipeline trains a linear model with a fixed 80/20 split and uses K-means on invoice-level spend, quantity and rating. The generated sales value is defined by unit price × quantity × 1.05 (rounded), so the arithmetic baseline is included to avoid misinterpreting model accuracy as forecasting ability. There is no repeat-customer ID; the clusters represent transactions, not tracked individual customers.")
code("""metrics = json.loads((root / 'outputs/metrics.json').read_text())
display(pd.DataFrame([{'test rows':metrics['test_rows'],'MAE (INR)':metrics['mae'],'R²':metrics['r2'],'formula baseline MAE':metrics['simulation_formula_baseline_mae']}]))
display(pd.DataFrame(metrics['segments']))
for name in ['08_actual_vs_predicted_sales.png','09_transaction_segments.png']:
    display(Image(filename=str(root / 'outputs/charts' / name)))
""")
md(f"""## 4. Findings for the included synthetic dataset

- Raw rows: 1,002; cleaned, distinct invoices: 1,000.
- Total simulated sales: INR {total:,.2f}.
- Top branch: **{branch}**; top product line: **{product}**.
- Highest total sales hour: **{hour:02d}:00**.
- Member median: INR {median['Member']:.2f}; Normal median: INR {median['Normal']:.2f}. Membership does not establish a causal effect.
- Held-out linear model: MAE INR {metrics['mae']:.2f}; R² {metrics['r2']:.3f}. Formula baseline MAE INR {metrics['simulation_formula_baseline_mae']:.4f}.

These are demonstration results, not measured retailer KPIs, customer-level segmentation, or a future sales forecast. On real, consented data one could test staffing patterns, loyalty hypotheses and repeat-customer cohorts with suitable IDs and time-based validation.""")
notebook={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python","version":"3.12"}},"nbformat":4,"nbformat_minor":4}
(NOTEBOOKS / "Supermarket_Sales_Analysis.ipynb").write_text(json.dumps(notebook,indent=1,ensure_ascii=False)+"\n",encoding="utf-8")
print("Notebook created.")
