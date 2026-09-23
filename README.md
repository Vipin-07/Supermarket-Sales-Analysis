<div align="center">

# 🛒 Supermarket Sales Analysis

### 📊 Data Analytics + Machine Learning + AI Insights

**An end-to-end data analytics project exploring supermarket sales, customer behavior, product performance, and predictive insights.**

<br>

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-Visualization-4C72B0?style=for-the-badge)](https://seaborn.pydata.org/)

<br>

![GitHub repo size](https://img.shields.io/github/repo-size/VipinBhardwaj-07/Supermarket-Sales-Analysis?style=flat-square)
![GitHub stars](https://img.shields.io/github/stars/VipinBhardwaj-07/Supermarket-Sales-Analysis?style=flat-square)
![GitHub last commit](https://img.shields.io/github/last-commit/VipinBhardwaj-07/Supermarket-Sales-Analysis?style=flat-square)

</div>

---

## 📌 Table of Contents

- [📖 About the Project](#-about-the-project)
- [🎯 Project Objectives](#-project-objectives)
- [✨ Key Highlights](#-key-highlights)
- [📊 Dataset](#-dataset)
- [🧰 Tech Stack](#-tech-stack)
- [🔍 Analysis Performed](#-analysis-performed)
- [🤖 Machine Learning](#-machine-learning)
- [📈 Key Results](#-key-results)
- [📊 Visualizations](#-visualizations)
- [📁 Project Structure](#-project-structure)
- [⚙️ Installation & Setup](#️-installation--setup)
- [🚀 How to Run](#-how-to-run)
- [📄 Project Report](#-project-report)
- [🎓 Internship Context](#-internship-context)
- [👨‍💻 Author](#-author)

---

# 📖 About the Project

**Supermarket Sales Analysis** is an end-to-end **Data Analytics with AI** project developed to analyze supermarket transaction data and transform raw sales records into meaningful business insights.

The project follows a complete analytics workflow:

> **Raw Data → Data Cleaning → Exploratory Data Analysis → Visualization → Machine Learning → Customer Segmentation → Business Insights**

The analysis focuses on:

- 🛍️ Product performance
- 🏪 Branch-wise sales
- 📅 Sales trends
- ⏰ Peak shopping hours
- 👥 Customer behavior
- 💳 Payment preferences
- 📈 Sales prediction
- 🎯 Customer segmentation

The project also demonstrates how **Machine Learning can be integrated into a traditional data analytics workflow**.

---

# 🎯 Project Objectives

The main objectives of this project are:

1. Clean and prepare supermarket transaction data.
2. Perform exploratory data analysis (EDA).
3. Identify important sales and customer trends.
4. Visualize business performance through meaningful charts.
5. Build a machine learning model to predict sales.
6. Segment customers using K-Means clustering.
7. Generate actionable business insights.
8. Present the complete analysis through a Jupyter Notebook and PDF report.

---

# ✨ Key Highlights

| Feature | Description |
|---|---|
| 🧹 Data Cleaning | Duplicate removal, missing-value handling and feature preparation |
| 📊 EDA | Sales, customers, products, branches and time-based analysis |
| 📈 Visualization | 9 analytical charts |
| 🤖 Sales Prediction | Linear Regression |
| 🎯 Customer Segmentation | K-Means Clustering |
| 📓 Notebook | Complete executed analysis |
| 📄 Report | Detailed PDF project report |
| 🔁 Reproducible | Scripts included to regenerate analysis |

---

# 📊 Dataset

The project uses a **synthetically generated supermarket transaction dataset** containing:

### Dataset Size

- **1,000 transactions**
- Multiple supermarket branches
- Multiple product categories
- Member and Normal customers
- Multiple payment methods
- Transaction dates and hours

### Important Features

| Feature | Description |
|---|---|
| `invoice_id` | Unique transaction identifier |
| `branch` | Supermarket branch |
| `city` | City/location |
| `customer_type` | Member or Normal |
| `gender` | Customer gender |
| `product_line` | Product category |
| `unit_price` | Price per unit |
| `quantity` | Quantity purchased |
| `sales` | Total transaction value |
| `date` | Transaction date |
| `hour` | Transaction hour |
| `payment_method` | Payment method |
| `rating` | Customer rating |

> **Note:** The dataset is synthetically generated using `src/generate_data.py` for reproducibility. The project pipeline is designed so that a compatible official dataset can be substituted and analyzed using the same workflow.

---

# 🧰 Tech Stack

### Programming

- 🐍 Python

### Data Analysis

- Pandas
- NumPy

### Data Visualization

- Matplotlib
- Seaborn

### Machine Learning

- Scikit-learn
- Linear Regression
- K-Means Clustering
- StandardScaler
- One-Hot Encoding

### Development & Documentation

- Jupyter Notebook
- Git
- GitHub
- PDF Report

---

# 🔍 Analysis Performed

## 1️⃣ Data Cleaning

The dataset was prepared through:

- Duplicate removal
- Missing-value treatment
- Date conversion
- Gender standardization
- Feature engineering
- Statistical summary generation

The cleaned dataset is saved as:

```text
data/supermarket_sales_clean.csv
