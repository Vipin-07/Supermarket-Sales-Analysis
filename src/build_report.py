"""Build a compact report from actual pipeline outputs and computed findings."""
import json
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
from paths import DATA, OUTPUTS, CHARTS, REPORT

raw = pd.read_csv(DATA / "supermarket_sales.csv")
df = pd.read_csv(DATA / "supermarket_sales_clean.csv")
metrics = json.loads((OUTPUTS / "metrics.json").read_text())
branch = df.groupby("branch").sales.sum().sort_values(ascending=False)
products = df.groupby("product_line").sales.sum().sort_values(ascending=False)
hours = df.groupby("hour").sales.sum().sort_values(ascending=False)
medians = df.groupby("customer_type").sales.median()

NAVY = colors.HexColor("#152943")
TEAL = colors.HexColor("#147C79")
styles = getSampleStyleSheet()
styles["Title"].textColor = NAVY
styles["Heading1"].textColor = TEAL
styles["Heading2"].textColor = NAVY
body = ParagraphStyle("BodyCopy", parent=styles["BodyText"], fontSize=10, leading=14, spaceAfter=8)
caption = ParagraphStyle("Caption", parent=body, textColor=colors.HexColor("#44566C"), fontSize=9, leading=12)
subtitle = ParagraphStyle("Subtitle", parent=styles["Heading2"], alignment=TA_CENTER, textColor=TEAL)
story = []

def p(text, style=body): story.append(Paragraph(text, style))
def heading(text): p(text, styles["Heading1"])
def graphic(name, text, width=5.8, height=2.4):
    story.append(Image(str(CHARTS/name), width=width*inch, height=height*inch, kind="proportional"))
    p(text, caption)

def table(rows, widths):
    t=Table(rows, colWidths=[w*inch for w in widths], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),9),
        ("BOTTOMPADDING",(0,0),(-1,-1),7),("TOPPADDING",(0,0),(-1,-1),7),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.HexColor("#ECF4F3"),colors.white]),
        ("LINEBELOW",(0,0),(-1,0),1,TEAL),("VALIGN",(0,0),(-1,-1),"MIDDLE")
    ]))
    story.append(t);story.append(Spacer(1,10))

def page_number(canvas, doc):
    canvas.setFont("Helvetica", 8);canvas.setFillColor(colors.HexColor("#44566C"))
    canvas.drawString(40,24,"Vipin Bhardwaj  |  IBM SkillsBuild project  |  Synthetic demo")
    canvas.drawRightString(A4[0]-40,24,str(doc.page))

p("Supermarket Sales Analysis", styles["Title"])
p("Data Analytics with AI | Project report", subtitle)
p("Vipin Bhardwaj · IBM SkillsBuild / AICTE / BharatCares · 2026", caption)
story.append(Spacer(1,10))
heading("01 · Project overview")
p("This project demonstrates a reproducible analytics workflow on a <b>synthetic</b> supermarket dataset. It is an educational project, not a report on an actual retailer.")
table([["Metric", "Verified from included data"],
       ["Raw / clean records",f"{len(raw):,} / {len(df):,}"],
       ["Duplicate rows removed",str(raw.duplicated().sum())],
       ["Missing ratings in raw data",str(raw.rating.isna().sum())],
       ["Total simulated sales (INR)",f"{df.sales.sum():,.2f}"],
       ["Distinct invoice IDs",f"{df.invoice_id.nunique():,}"]],[3.1,3.0])
heading("Method")
p("Generate synthetic transactions; remove duplicates; normalize categorical text; impute missing ratings with the median; derive month and weekday; create EDA charts; run a fixed train/test regression and invoice-level K-means clustering.")
p("<b>Important:</b> Sales are calculated by the generator from unit price, quantity and a 5% simulation factor. The nominal INR units and branch labels are fictional. The dataset lacks a stable customer identifier, so clustering represents invoices rather than repeat shoppers.")

story.append(PageBreak());heading("02 · Sales by branch and product")
graphic("01_sales_by_product_line.png",f"Highest simulated product-line sales: {products.index[0]} (INR {products.iloc[0]:,.2f}).")
graphic("02_sales_by_branch.png",f"Highest simulated branch sales: {branch.index[0]} (INR {branch.iloc[0]:,.2f}).")
table([["Branch","Simulated sales (INR)"]]+[[str(k),f"{v:,.2f}"] for k,v in branch.items()],[3.8,2.3])

story.append(PageBreak());heading("03 · Timing and buying patterns")
graphic("03_monthly_sales_trend.png","Monthly totals in the simulation period.")
graphic("04_sales_by_hour.png",f"Highest total sales hour: {int(hours.index[0]):02d}:00. This is generated, not observed shopping behaviour.")
p(f"Median spend by simulated customer type: Member INR {medians['Member']:.2f}; Normal INR {medians['Normal']:.2f}. These figures do not establish a loyalty-program effect.")
p("Additional payment-method, customer-type and correlation charts are supplied in outputs/charts/.",caption)

story.append(PageBreak());heading("04 · Transaction-value regression")
p("A linear regression pipeline uses scaled numeric features and one-hot encoded categories, with an 80/20 deterministic split.")
table([["Evaluation measure","Value"],
       ["Test invoices",str(metrics["test_rows"])],
       ["Mean absolute error (INR)",f"{metrics['mae']:.2f}"],
       ["R²",f"{metrics['r2']:.3f}"],
       ["Known generator formula MAE (INR)",f"{metrics['simulation_formula_baseline_mae']:.4f}"]],[3.9,2.2])
graphic("08_actual_vs_predicted_sales.png","Held-out predictions versus the simulated transaction total.",4.7,4.0)
p("<b>Interpretation:</b> The model is an exercise in preprocessing, fitting and evaluation. The target is constructed directly from input price and quantity, and the known arithmetic baseline is more appropriate for this dataset. These results do not demonstrate future demand forecasting.")

story.append(PageBreak());heading("05 · Invoice-level segmentation")
p("K-means (k=3) groups invoices by standardized spend, quantity and rating. Labels reflect the mean simulated spend; they are not identified customer cohorts.")
rows=[["Segment","Invoices","Avg. spend","Avg. qty","Avg. rating"]]
for s in metrics["segments"]:
    rows.append([str(s["segment_label"]),str(s["count"]),f'{s["avg_spend"]:.2f}',f'{s["avg_qty"]:.2f}',f'{s["avg_rating"]:.2f}'])
table(rows,[1.4,1.0,1.4,1.15,1.15])
graphic("09_transaction_segments.png","Three invoice-level clusters on simulated spend and quantity.",5.6,3.35)
heading("Next steps for a real dataset")
p("Validate time patterns against actual demand, test loyalty hypotheses rather than assuming causation, obtain appropriately authorized repeat-customer identifiers, compare models with meaningful baselines, and use time-based validation before forecasting. Never transfer these simulated findings directly to business decisions.")

doc=SimpleDocTemplate(str(REPORT/"Supermarket_Sales_Analysis_Report.pdf"),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=35,bottomMargin=42,title="Supermarket Sales Analysis",author="Vipin Bhardwaj")
doc.build(story,onFirstPage=page_number,onLaterPages=page_number)
print("Report built.")
