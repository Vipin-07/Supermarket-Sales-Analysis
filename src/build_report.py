from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
)
from reportlab.lib import colors

styles = getSampleStyleSheet()
title_style = ParagraphStyle("TitleC", parent=styles["Title"], alignment=TA_CENTER)
h1 = styles["Heading1"]
h2 = styles["Heading2"]
body = styles["Normal"]
italic = ParagraphStyle("Italic", parent=body, fontName="Helvetica-Oblique", textColor=colors.grey)

doc = SimpleDocTemplate(
    "report/Supermarket_Sales_Analysis_Report.pdf",
    pagesize=A4,
    topMargin=0.8 * inch,
    bottomMargin=0.8 * inch,
)
story = []

story.append(Paragraph("Supermarket Sales Analysis", title_style))
story.append(Paragraph("Data Analytics with AI — Project Report", ParagraphStyle("Sub", parent=styles["Heading2"], alignment=TA_CENTER)))
story.append(Spacer(1, 10))
story.append(Paragraph("AICTE | IBM SkillsBuild Data Analytics with AI Internship Program 2026", italic))
story.append(Paragraph("BharatCares, in collaboration with IBM", italic))
story.append(Spacer(1, 20))

story.append(Paragraph("1. Introduction", h1))
story.append(Paragraph(
    "This project applies the Data Analytics with AI concepts covered across the internship's masterclasses "
    "(Data Fundamentals, Data Cleaning &amp; Preparation, AI for Data Analytics, and Business Solutions with IBM BOB) "
    "to a supermarket sales dataset. The goal is to clean and explore the data, extract business insights, and "
    "layer AI/ML techniques on top to generate predictive and segmentation-based value for the business.",
    body,
))
story.append(Spacer(1, 12))

story.append(Paragraph("2. Dataset", h1))
story.append(Paragraph(
    "The dataset contains 1,000 supermarket transactions across three branches (Delhi, Mumbai, Bengaluru), "
    "covering product line, unit price, quantity, sales value, date/time, customer type, gender, payment method, "
    "and customer rating. A few realistic data-quality issues (duplicates, inconsistent text casing, missing "
    "ratings) were intentionally present and resolved during cleaning.",
    body,
))
story.append(Spacer(1, 12))

story.append(Paragraph("3. Methodology", h1))
for item in [
    "<b>Data Cleaning:</b> removed duplicate records, standardized categorical text, imputed missing ratings with the median.",
    "<b>Exploratory Data Analysis:</b> examined sales by product line, branch, time of day, month, customer type, and payment method; checked correlations between numeric variables.",
    "<b>AI — Sales Prediction:</b> trained a Linear Regression model (with one-hot encoded categorical features) to predict transaction sales value.",
    "<b>AI — Customer Segmentation:</b> applied K-Means clustering (k=3) on spend, quantity, and rating to group customers into Budget, Regular, and High-Value segments.",
]:
    story.append(Paragraph("• " + item, body))
    story.append(Spacer(1, 4))
story.append(Spacer(1, 10))

story.append(PageBreak())
story.append(Paragraph("4. Exploratory Data Analysis — Key Charts", h1))

charts = [
    ("outputs/charts/01_sales_by_product_line.png", "Total sales by product line — Food &amp; Beverages and Electronic Accessories lead."),
    ("outputs/charts/02_sales_by_branch.png", "Total sales by branch — Branch B (Mumbai) generates the highest revenue."),
    ("outputs/charts/03_monthly_sales_trend.png", "Monthly sales trend across the observed period."),
    ("outputs/charts/04_sales_by_hour.png", "Sales by hour of day — clear evening peak."),
    ("outputs/charts/05_customer_type_spending.png", "Spending distribution: Member vs Normal customers."),
    ("outputs/charts/06_payment_method_share.png", "Payment method share across transactions."),
    ("outputs/charts/07_correlation_heatmap.png", "Correlation heatmap of numeric features."),
]

for path, caption in charts:
    story.append(Image(path, width=5.5 * inch, height=5.5 * inch * 0.75, kind="proportional"))
    story.append(Paragraph(caption, italic))
    story.append(Spacer(1, 14))

story.append(PageBreak())
story.append(Paragraph("5. AI-Powered Insights", h1))

story.append(Paragraph("5.1 Sales Prediction (Linear Regression)", h2))
story.append(Paragraph(
    "The regression model achieved an R² of approximately 0.89 and a Mean Absolute Error of about ₹54, "
    "indicating that unit price, quantity, and other transaction attributes explain most of the variation "
    "in sales value. This model can support lightweight sales forecasting for planning purposes.",
    body,
))
story.append(Image("outputs/charts/08_actual_vs_predicted_sales.png", width=4.5 * inch, height=4.5 * inch, kind="proportional"))
story.append(Spacer(1, 14))

story.append(Paragraph("5.2 Customer Segmentation (K-Means)", h2))
story.append(Paragraph(
    "Three natural customer segments emerged from clustering on spend, quantity, and rating:",
    body,
))
story.append(Spacer(1, 6))

table_data = [
    ["Segment", "Avg. Spend (₹)", "Avg. Quantity", "Avg. Rating"],
    ["Budget", "162.72", "3.48", "5.94"],
    ["Regular", "225.55", "4.65", "8.30"],
    ["High-Value", "555.40", "8.47", "6.65"],
]
t = Table(table_data, hAlign="LEFT", colWidths=[1.4 * inch, 1.5 * inch, 1.3 * inch, 1.2 * inch])
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f62fe")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("ALIGN", (1, 0), (-1, -1), "CENTER"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.white]),
]))
story.append(t)
story.append(Spacer(1, 14))
story.append(Image("outputs/charts/09_customer_segments.png", width=4.8 * inch, height=4.1 * inch, kind="proportional"))
story.append(Spacer(1, 14))

story.append(PageBreak())
story.append(Paragraph("6. Key Findings", h1))
for item in [
    "Food and Beverages and Electronic Accessories are the top-selling product lines.",
    "Branch B (Mumbai) leads in total sales among the three branches.",
    "Sales peak in the early evening hours (after-work shopping behaviour).",
    "Member customers show a higher median spend than Normal customers.",
    "The regression model explains ~89% of variance in transaction sales.",
    "Customers cluster into Budget, Regular, and High-Value segments, with High-Value spending over 3x Budget.",
]:
    story.append(Paragraph("• " + item, body))
    story.append(Spacer(1, 4))

story.append(Spacer(1, 10))
story.append(Paragraph("7. Business Recommendations", h1))
for item in [
    "Run targeted promotions and loyalty perks for the High-Value customer segment.",
    "Investigate the lower satisfaction ratings in the Budget segment to identify service/quality gaps.",
    "Align staffing and inventory levels with peak evening shopping hours.",
    "Expand the Member loyalty program, given its clear association with higher spend.",
    "Use the regression model as a lightweight forecasting tool to support inventory and staffing decisions.",
]:
    story.append(Paragraph("• " + item, body))
    story.append(Spacer(1, 4))

story.append(Spacer(1, 16))
story.append(Paragraph("8. Conclusion", h1))
story.append(Paragraph(
    "This project demonstrates an end-to-end data analytics with AI workflow — from data cleaning and "
    "exploratory analysis to predictive modelling and customer segmentation — applied to a realistic supermarket "
    "sales scenario, consistent with the skills covered across the IBM SkillsBuild Data Analytics with AI "
    "masterclass series.",
    body,
))

doc.build(story)
print("Report built -> report/Supermarket_Sales_Analysis_Report.pdf")
