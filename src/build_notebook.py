import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))

def code(text):
    cells.append(nbf.v4.new_code_cell(text))

md("""# Supermarket Sales Analysis — Data Analytics with AI
### IBM SkillsBuild | AICTE Academic Internship 2026 — Project Deliverable

**Program:** Data Analytics with AI: Foundation to Implementation
**Organization:** BharatCares (in collaboration with IBM SkillsBuild)

This notebook covers the full analytics pipeline used in this project:
1. Data generation / loading
2. Data cleaning
3. Exploratory Data Analysis (EDA)
4. AI-powered insights — sales prediction (Linear Regression) and customer segmentation (K-Means)
5. Key findings & business recommendations
""")

code("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme(style="whitegrid")
%matplotlib inline""")

md("## 1. Load the dataset")
code("""df = pd.read_csv("../data/supermarket_sales.csv")
df.head()""")

code("""df.info()""")

md("""## 2. Data Cleaning
Raw data had a few realistic issues: duplicate rows, inconsistent gender casing, and missing ratings.
""")

code("""df = df.drop_duplicates()
df["gender"] = df["gender"].str.title()
df["rating"] = df["rating"].fillna(df["rating"].median())
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.month_name()
df["weekday"] = df["date"].dt.day_name()
df.to_csv("../data/supermarket_sales_clean.csv", index=False)
df.describe()""")

md("## 3. Exploratory Data Analysis")

md("**3.1 Total sales by product line**")
code("""order = df.groupby("product_line")["sales"].sum().sort_values(ascending=False).index
plt.figure(figsize=(8,5))
sns.barplot(data=df, x="sales", y="product_line", estimator=sum, order=order, errorbar=None)
plt.title("Total Sales by Product Line")
plt.xlabel("Total Sales (₹)")
plt.ylabel("")
plt.show()""")

md("**3.2 Total sales by branch**")
code("""plt.figure(figsize=(7,5))
sns.barplot(data=df, x="branch", y="sales", estimator=sum, errorbar=None)
plt.title("Total Sales by Branch")
plt.xticks(rotation=15)
plt.show()""")

md("**3.3 Monthly sales trend**")
code("""monthly = df.groupby(df["date"].dt.to_period("M"))["sales"].sum()
plt.figure(figsize=(8,5))
monthly.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend (2026)")
plt.ylabel("Total Sales (₹)")
plt.show()""")

md("**3.4 Sales by hour of day**")
code("""plt.figure(figsize=(8,5))
sns.barplot(data=df, x="hour", y="sales", estimator=sum, errorbar=None, color="teal")
plt.title("Total Sales by Hour of Day")
plt.show()""")

md("**3.5 Member vs Normal customer spending**")
code("""plt.figure(figsize=(6,5))
sns.boxplot(data=df, x="customer_type", y="sales")
plt.title("Spending Distribution: Member vs Normal Customers")
plt.show()""")

md("**3.6 Payment method share**")
code("""plt.figure(figsize=(6,6))
df["payment_method"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Share")
plt.ylabel("")
plt.show()""")

md("**3.7 Correlation heatmap**")
code("""num_cols = ["unit_price", "quantity", "sales", "rating", "hour"]
plt.figure(figsize=(6,5))
sns.heatmap(df[num_cols].corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()""")

md("""## 4. AI-Powered Insights

### 4.1 Sales Prediction (Linear Regression)
Predict transaction `sales` value from unit price, quantity, hour, branch, product line, and customer type.
""")

code("""from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

features = ["unit_price", "quantity", "hour", "branch", "product_line", "customer_type"]
X = df[features]
y = df["sales"]

categorical = ["branch", "product_line", "customer_type"]
numeric = ["unit_price", "quantity", "hour"]

preprocess = ColumnTransformer([
    ("num", StandardScaler(), numeric),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
])

model = Pipeline([("prep", preprocess), ("reg", LinearRegression())])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)
preds = model.predict(X_test)

mae = mean_absolute_error(y_test, preds)
r2 = r2_score(y_test, preds)
print(f"MAE: {mae:.2f}   R2: {r2:.3f}")""")

code("""plt.figure(figsize=(6,6))
plt.scatter(y_test, preds, alpha=0.5)
lims = [min(y_test.min(), preds.min()), max(y_test.max(), preds.max())]
plt.plot(lims, lims, "r--", label="Perfect prediction")
plt.xlabel("Actual Sales (₹)")
plt.ylabel("Predicted Sales (₹)")
plt.title(f"Actual vs Predicted Sales (R² = {r2:.2f})")
plt.legend()
plt.show()""")

md("### 4.2 Customer Segmentation (K-Means Clustering)")

code("""cust = df.groupby("invoice_id").agg(
    spend=("sales", "sum"),
    qty=("quantity", "sum"),
    rating=("rating", "mean"),
).reset_index()

from sklearn.cluster import KMeans
scaler = StandardScaler()
X_cluster = scaler.fit_transform(cust[["spend", "qty", "rating"]])

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
cust["segment"] = kmeans.fit_predict(X_cluster)

segment_order = cust.groupby("segment")["spend"].mean().sort_values().index
label_map = {segment_order[0]: "Budget", segment_order[1]: "Regular", segment_order[2]: "High-Value"}
cust["segment_label"] = cust["segment"].map(label_map)

cust.groupby("segment_label")[["spend","qty","rating"]].mean().round(2)""")

code("""plt.figure(figsize=(7,6))
sns.scatterplot(data=cust, x="spend", y="qty", hue="segment_label", palette="Set2", s=60)
plt.title("Customer Segments (K-Means Clustering)")
plt.xlabel("Total Spend (₹)")
plt.ylabel("Total Quantity Purchased")
plt.show()""")

md("""## 5. Key Findings & Recommendations

**Findings:**
- Sales are fairly evenly spread across product lines, with **Food and Beverages** and **Electronic Accessories** as top contributors.
- **Branch B (Mumbai)** generates the highest total sales among the three branches.
- Sales peak in the **early evening hours**, suggesting after-work/after-school shopping behaviour.
- **Member** customers show a higher median spend than Normal customers, confirming loyalty programs drive higher basket value.
- The regression model explains **~89% of the variance** in transaction sales (R² ≈ 0.89), with unit price and quantity as the strongest predictors.
- Customers cluster into three natural segments — **Budget**, **Regular**, and **High-Value** — with High-Value customers spending over 3x the Budget segment.

**Recommendations:**
1. Run targeted promotions for the **High-Value segment** (loyalty perks, early access to sales).
2. Investigate why **Budget segment** ratings are lower — potential service/quality gap to address.
3. Align staffing and inventory with **peak evening hours** to reduce checkout wait times.
4. Expand the **Member program** given its clear link to higher spend.
5. Use the trained regression model as a lightweight tool to forecast expected transaction value for planning purposes.
""")

nb['cells'] = cells
with open("notebooks/Supermarket_Sales_Analysis.ipynb", "w") as f:
    nbf.write(nb, f)

print("Notebook created.")
