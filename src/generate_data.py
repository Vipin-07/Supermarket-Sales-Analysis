"""
generate_data.py
-----------------
Generates a realistic synthetic "Supermarket Sales" dataset for the
IBM SkillsBuild | AICTE Data Analytics with AI internship project.

Run:
    python src/generate_data.py

Output:
    data/supermarket_sales.csv
"""

from paths import DATA, OUTPUTS, CHARTS
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

N_ROWS = 1000

branches = ["Branch A - Delhi", "Branch B - Mumbai", "Branch C - Bengaluru"]
cities = {"Branch A - Delhi": "Delhi", "Branch B - Mumbai": "Mumbai", "Branch C - Bengaluru": "Bengaluru"}
customer_types = ["Member", "Normal"]
genders = ["Male", "Female"]
product_lines = [
    "Electronic Accessories",
    "Fashion Accessories",
    "Food and Beverages",
    "Health and Beauty",
    "Home and Lifestyle",
    "Sports and Travel",
]
payment_methods = ["Cash", "Credit Card", "UPI/Wallet"]

start_date = datetime(2026, 1, 1)
end_date = datetime(2026, 8, 31)
date_range_days = (end_date - start_date).days

rows = []
for i in range(1, N_ROWS + 1):
    branch = np.random.choice(branches, p=[0.35, 0.4, 0.25])
    city = cities[branch]
    customer_type = np.random.choice(customer_types, p=[0.45, 0.55])
    gender = np.random.choice(genders)
    product_line = np.random.choice(
        product_lines, p=[0.18, 0.15, 0.22, 0.17, 0.16, 0.12]
    )
    unit_price = round(np.random.uniform(10, 100), 2)
    quantity = int(np.random.randint(1, 11))

    # The synthetic generator gives some members an extra unit; this is an assumption, not a measured causal effect.
    if customer_type == "Member":
        quantity = min(10, quantity + np.random.choice([0, 1], p=[0.6, 0.4]))

    tax_rate = 0.05  # simulation factor, not a statement of applicable tax law
    sales = round(unit_price * quantity * (1 + tax_rate), 2)

    order_date = start_date + timedelta(days=int(np.random.randint(0, date_range_days)))
    hour = np.random.choice(
        range(10, 21),
        p=[0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11, 0.11, 0.11, 0.11, 0.11][:11]
    )
    payment = np.random.choice(payment_methods, p=[0.3, 0.35, 0.35])
    rating = round(np.clip(np.random.normal(7, 1.5), 4, 10), 1)

    rows.append(
        {
            "invoice_id": f"INV-{1000+i}",
            "branch": branch,
            "city": city,
            "customer_type": customer_type,
            "gender": gender,
            "product_line": product_line,
            "unit_price": unit_price,
            "quantity": quantity,
            "sales": sales,
            "date": order_date.strftime("%Y-%m-%d"),
            "hour": hour,
            "payment_method": payment,
            "rating": rating,
        }
    )

df = pd.DataFrame(rows)

# Inject a few realistic data-quality issues for the "data cleaning" step
dirty_idx = np.random.choice(df.index, size=15, replace=False)
df.loc[dirty_idx[:5], "rating"] = np.nan
df.loc[dirty_idx[5:10], "gender"] = df.loc[dirty_idx[5:10], "gender"].str.upper()
df = pd.concat([df, df.loc[dirty_idx[10:12]]], ignore_index=True)  # duplicate rows

df.to_csv(DATA / "supermarket_sales.csv", index=False)
print(f"Generated {len(df)} rows -> data/supermarket_sales.csv")
