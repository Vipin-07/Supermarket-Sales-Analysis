"""
ai_insights.py
---------------
AI-powered insights for the Supermarket Sales Analysis project:
  1. Sales prediction using Linear Regression
  2. Transaction segmentation using K-Means clustering

Run:
    python src/ai_insights.py

Outputs:
    outputs/charts/08_actual_vs_predicted_sales.png
    outputs/charts/09_transaction_segments.png
    outputs/model_metrics.txt
"""

from paths import DATA, OUTPUTS, CHARTS
import json
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.cluster import KMeans

sns.set_theme(style="whitegrid")

df = pd.read_csv(DATA / "supermarket_sales_clean.csv")

# =========================================================
# 1. SALES PREDICTION (Linear Regression)
# =========================================================
features = ["unit_price", "quantity", "hour", "branch", "product_line", "customer_type"]
target = "sales"

X = df[features]
y = df[target]

categorical = ["branch", "product_line", "customer_type"]
numeric = ["unit_price", "quantity", "hour"]

preprocess = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
    ]
)

model = Pipeline(steps=[("prep", preprocess), ("reg", LinearRegression())])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)
preds = model.predict(X_test)

mae = mean_absolute_error(y_test, preds)
r2 = r2_score(y_test, preds)
# The target is constructed from these fields by the generator. This is a
# transparent arithmetic baseline, not a forecast or a claim about real sales.
baseline = (X_test.unit_price * X_test.quantity * 1.05).round(2)
baseline_mae = mean_absolute_error(y_test, baseline)

with open(OUTPUTS / "model_metrics.txt", "w") as f:
    f.write("Sales Prediction Model (Linear Regression)\n")
    f.write("-------------------------------------------\n")
    f.write(f"Mean Absolute Error: {mae:.2f}\n")
    f.write(f"R^2 Score: {r2:.3f}\n")
    f.write(f"Known simulation formula baseline MAE: {baseline_mae:.4f}\n")
    f.write("Synthetic transaction-value estimation; not future-demand forecasting.\n\n")

plt.figure(figsize=(6, 6))
plt.scatter(y_test, preds, alpha=0.5)
lims = [min(y_test.min(), preds.min()), max(y_test.max(), preds.max())]
plt.plot(lims, lims, "r--", label="Perfect prediction")
plt.xlabel("Actual Sales (₹)")
plt.ylabel("Predicted Sales (₹)")
plt.title(f"Actual vs Predicted Sales (R² = {r2:.2f})")
plt.legend()
plt.tight_layout()
plt.savefig(CHARTS / "08_actual_vs_predicted_sales.png", dpi=150)
plt.close()

# =========================================================
# 2. TRANSACTION SEGMENTATION (K-Means)
# =========================================================
cust = df.groupby(["invoice_id"]).agg(
    spend=("sales", "sum"),
    qty=("quantity", "sum"),
    rating=("rating", "mean"),
).reset_index()

scaler = StandardScaler()
X_cluster = scaler.fit_transform(cust[["spend", "qty", "rating"]])

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
cust["segment"] = kmeans.fit_predict(X_cluster)

segment_labels = (
    cust.groupby("segment")["spend"].mean().sort_values().index
)
label_map = {segment_labels[0]: "Budget", segment_labels[1]: "Regular", segment_labels[2]: "High-Value"}
cust["segment_label"] = cust["segment"].map(label_map)

with open(OUTPUTS / "model_metrics.txt", "a") as f:
    f.write("Transaction Segmentation (K-Means, k=3)\n")
    f.write("-------------------------------------\n")
    f.write(cust.groupby("segment_label")[["spend", "qty", "rating"]].mean().round(2).to_string())
    f.write("\nInvoice-level clusters; dataset has no persistent customer identifier.")
    f.write("\n")

plt.figure(figsize=(7, 6))
sns.scatterplot(data=cust, x="spend", y="qty", hue="segment_label", palette="Set2", s=60)
plt.title("Transaction Segments (K-Means Clustering)")
plt.xlabel("Total Spend (₹)")
plt.ylabel("Total Quantity Purchased")
plt.tight_layout()
plt.savefig(CHARTS / "09_transaction_segments.png", dpi=150)
plt.close()

cust.to_csv(OUTPUTS / "transaction_segments.csv", index=False)

segment_summary = cust.groupby("segment_label").agg(count=("invoice_id", "count"), avg_spend=("spend", "mean"), avg_qty=("qty", "mean"), avg_rating=("rating", "mean")).round(2)
metrics = {
    "experiment": "Synthetic transaction-value regression",
    "test_rows": int(len(y_test)), "mae": float(mae), "r2": float(r2),
    "simulation_formula_baseline_mae": float(baseline_mae),
    "limitation": "Price and quantity define the simulated target; this is not a forecast.",
    "segments": segment_summary.reset_index().to_dict(orient="records"),
}
(OUTPUTS / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
print("AI insights complete.")
print(f"Sales model -> MAE: {mae:.2f}, R2: {r2:.3f}")
print("Transaction segments saved to outputs/transaction_segments.csv")
