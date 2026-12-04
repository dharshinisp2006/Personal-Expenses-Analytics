
import os
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, Image, PageBreak
)

# Load cleaned expense data
df = pd.read_csv("datasets/processed/cleaned_expenses.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Calculate summary
total = df["Amount"].sum()
average = df["Amount"].mean()
highest = df["Amount"].max()
transactions = len(df)

category_data = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
monthly_data = df.groupby(df["Date"].dt.to_period("M"))["Amount"].sum()
payment_data = df.groupby("Payment_Method")["Amount"].sum().sort_values(ascending=False)

# Create reports folder if needed
os.makedirs("reports", exist_ok=True)

pdf = SimpleDocTemplate(
    "reports/Personal_Expense_Analytics_Report.pdf",
    pagesize=A4,
    rightMargin=40,
    leftMargin=40,
    topMargin=40,
    bottomMargin=40
)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="ReportTitle",
    parent=styles["Title"],
    fontSize=22,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=15
))

story = []

# Title
story.append(Paragraph("Personal Expense Analytics Report", styles["ReportTitle"]))
story.append(Paragraph(
    "A data-driven analysis of personal spending patterns",
    styles["Heading2"]
))
story.append(Spacer(1, 15))

story.append(Paragraph(
    "Dataset note: This project uses a synthetic expense dataset "
    "created for educational and demonstration purposes.",
    styles["BodyText"]
))
story.append(Spacer(1, 20))

# Project overview
story.append(Paragraph("1. Project Overview", styles["Heading1"]))
story.append(Paragraph(
    "This project analyzes expense transactions using Python, Pandas, "
    "data visualization and Streamlit. It identifies spending patterns "
    "across categories, months and payment methods.",
    styles["BodyText"]
))
story.append(Spacer(1, 15))

# Financial summary
story.append(Paragraph("2. Financial Summary", styles["Heading1"]))

summary = [
    ["Metric", "Value"],
    ["Total Expenses", f"Rs. {total:,.2f}"],
    ["Average Transaction", f"Rs. {average:,.2f}"],
    ["Highest Transaction", f"Rs. {highest:,.2f}"],
    ["Total Transactions", str(transactions)]
]

table = Table(summary, colWidths=[220, 220])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 8),
    ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F0F4F8"))
]))
story.append(table)
story.append(Spacer(1, 20))

# Category analysis
story.append(Paragraph("3. Category-wise Spending", styles["Heading1"]))

category_table = [["Category", "Total Spending"]]
for category, amount in category_data.items():
    category_table.append([category, f"Rs. {amount:,.2f}"])

table = Table(category_table, colWidths=[220, 220])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 7)
]))
story.append(table)

story.append(Paragraph(
    f"Highest spending category: {category_data.idxmax()}",
    styles["BodyText"]
))
story.append(Spacer(1, 15))

# Monthly analysis
story.append(Paragraph("4. Monthly Spending Insights", styles["Heading1"]))

monthly_table = [["Month", "Total Spending"]]
for month, amount in monthly_data.items():
    monthly_table.append([str(month), f"Rs. {amount:,.2f}"])

table = Table(monthly_table, colWidths=[220, 220])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 7)
]))
story.append(table)

story.append(Paragraph(
    f"Highest spending month: {monthly_data.idxmax()}",
    styles["BodyText"]
))
story.append(Spacer(1, 15))

# Payment analysis
story.append(Paragraph("5. Payment Method Analysis", styles["Heading1"]))

payment_table = [["Payment Method", "Total Spending"]]
for method, amount in payment_data.items():
    payment_table.append([method, f"Rs. {amount:,.2f}"])

table = Table(payment_table, colWidths=[220, 220])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 7)
]))
story.append(table)
story.append(Spacer(1, 15))

# Add charts
story.append(PageBreak())
story.append(Paragraph("6. Data Visualizations", styles["Heading1"]))

chart_files = [
    "monthly_expenses.png",
    "category_expenses.png",
    "payment_methods.png",
    "daily_expenses.png",
    "expense_boxplot.png",
    "spending_heatmap.png"
]

for chart in chart_files:
    path = os.path.join("visualizations", chart)
    if os.path.exists(path):
        story.append(Paragraph(chart.replace(".png", "").replace("_", " ").title(),
                               styles["Heading2"]))
        story.append(Image(path, width=6.2 * inch, height=3.1 * inch))
        story.append(Spacer(1, 15))

# Conclusion
story.append(Paragraph("7. Conclusion", styles["Heading1"]))
story.append(Paragraph(
    "The project demonstrates how expense data can be cleaned, analyzed "
    "and visualized to understand spending behaviour. The interactive "
    "dashboard and downloadable reports make the results easier to explore.",
    styles["BodyText"]
))

# Generate PDF
pdf.build(story)

print("PDF report generated successfully!")
print("Location: reports/Personal_Expense_Analytics_Report.pdf")
