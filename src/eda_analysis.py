"""
eda_analysis.py
----------------
Data cleaning + Exploratory Data Analysis for the Supermarket Sales
Analysis project (IBM SkillsBuild | AICTE Data Analytics with AI).

Run:
    python src/eda_analysis.py

Outputs:
    data/supermarket_sales_clean.csv
    outputs/charts/*.png
    outputs/summary_stats.csv
"""

from paths import DATA, OUTPUTS, CHARTS
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# ---------- Load ----------
df = pd.read_csv(DATA / "supermarket_sales.csv")
print("Raw shape:", df.shape)

# ---------- Clean ----------
df = df.drop_duplicates()
df["gender"] = df["gender"].str.title()
df["rating"] = df["rating"].fillna(df["rating"].median())
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.month_name()
df["weekday"] = df["date"].dt.day_name()

print("Clean shape:", df.shape)
df.to_csv(DATA / "supermarket_sales_clean.csv", index=False)

# ---------- Summary stats ----------
summary = df[["unit_price", "quantity", "sales", "rating"]].describe()
summary.to_csv(OUTPUTS / "summary_stats.csv")
print(summary)

# ---------- Charts ----------

# 1. Sales by product line
plt.figure(figsize=(8, 5))
order = df.groupby("product_line")["sales"].sum().sort_values(ascending=False).index
sns.barplot(data=df, x="sales", y="product_line", estimator=sum, order=order, errorbar=None)
plt.title("Total Sales by Product Line")
plt.xlabel("Total Sales (₹)")
plt.ylabel("")
plt.tight_layout()
plt.savefig(CHARTS / "01_sales_by_product_line.png", dpi=150)
plt.close()

# 2. Sales by branch
plt.figure(figsize=(7, 5))
sns.barplot(data=df, x="branch", y="sales", estimator=sum, errorbar=None)
plt.title("Total Sales by Branch")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(CHARTS / "02_sales_by_branch.png", dpi=150)
plt.close()

# 3. Monthly sales trend
monthly = df.groupby(df["date"].dt.to_period("M"))["sales"].sum()
plt.figure(figsize=(8, 5))
monthly.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend (2026)")
plt.ylabel("Total Sales (₹)")
plt.xlabel("Month")
plt.tight_layout()
plt.savefig(CHARTS / "03_monthly_sales_trend.png", dpi=150)
plt.close()

# 4. Sales by hour of day
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="hour", y="sales", estimator=sum, errorbar=None, color="teal")
plt.title("Total Sales by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Total Sales (₹)")
plt.tight_layout()
plt.savefig(CHARTS / "04_sales_by_hour.png", dpi=150)
plt.close()

# 5. Customer type vs spending
plt.figure(figsize=(6, 5))
sns.boxplot(data=df, x="customer_type", y="sales")
plt.title("Spending Distribution: Member vs Normal Customers")
plt.tight_layout()
plt.savefig(CHARTS / "05_customer_type_spending.png", dpi=150)
plt.close()

# 6. Payment method share
plt.figure(figsize=(6, 6))
df["payment_method"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Share")
plt.ylabel("")
plt.tight_layout()
plt.savefig(CHARTS / "06_payment_method_share.png", dpi=150)
plt.close()

# 7. Correlation heatmap
plt.figure(figsize=(6, 5))
num_cols = ["unit_price", "quantity", "sales", "rating", "hour"]
sns.heatmap(df[num_cols].corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(CHARTS / "07_correlation_heatmap.png", dpi=150)
plt.close()

print("EDA complete. Charts saved to outputs/charts/")
