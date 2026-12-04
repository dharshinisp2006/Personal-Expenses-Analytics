
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned expense dataset
df = pd.read_csv("datasets/processed/cleaned_expenses.csv")

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Display basic dataset information
print("PERSONAL EXPENSE ANALYSIS")
print("-------------------------")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nDataset Shape:")
print(df.shape)




# 1. Overall Expense Analysis

total_expense = df["Amount"].sum()
total_transactions = df["Transaction_ID"].count()
average_expense = df["Amount"].mean()
highest_expense = df["Amount"].max()
lowest_expense = df["Amount"].min()

print("\n----- OVERALL EXPENSE SUMMARY -----")

print("Total Expense: ₹", round(total_expense, 2))
print("Total Transactions:", total_transactions)
print("Average Expense: ₹", round(average_expense, 2))
print("Highest Expense: ₹", round(highest_expense, 2))
print("Lowest Expense: ₹", round(lowest_expense, 2))



# 2. Monthly Expense Analysis

df["Month"] = df["Date"].dt.month_name()

monthly_expenses = df.groupby("Month")["Amount"].sum()

print("\n----- MONTHLY EXPENSE SUMMARY -----")
print(monthly_expenses)

highest_month = monthly_expenses.idxmax()
lowest_month = monthly_expenses.idxmin()

print("\nHighest Spending Month:", highest_month)
print("Lowest Spending Month:", lowest_month)



# 3. Category-wise Expense Analysis

category_expenses = df.groupby("Category")["Amount"].sum()

category_count = df["Category"].value_counts()

print("\n----- CATEGORY-WISE EXPENSE SUMMARY -----")

print("\nTotal Spending by Category:")
print(category_expenses)

print("\nNumber of Transactions by Category:")
print(category_count)

highest_category = category_expenses.idxmax()
lowest_category = category_expenses.idxmin()

print("\nHighest Spending Category:", highest_category)
print("Lowest Spending Category:", lowest_category)




# 4. Payment Method Analysis

payment_expenses = df.groupby("Payment_Method")["Amount"].sum()

payment_count = df["Payment_Method"].value_counts()

print("\n----- PAYMENT METHOD SUMMARY -----")

print("\nTotal Spending by Payment Method:")
print(payment_expenses)

print("\nNumber of Transactions by Payment Method:")
print(payment_count)

most_used_payment = payment_count.idxmax()

print("\nMost Used Payment Method:", most_used_payment)



# 5. Daily Expense Analysis

daily_expenses = df.groupby("Date")["Amount"].sum()

print("\n----- DAILY EXPENSE SUMMARY -----")

print(daily_expenses)

highest_day = daily_expenses.idxmax()
highest_daily_amount = daily_expenses.max()

print("\nHighest Spending Day:", highest_day)
print("Highest Daily Expense: ₹", round(highest_daily_amount, 2))




# 6. Monthly Expense Bar Chart

monthly_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_chart = df.groupby(
    df["Date"].dt.month
)["Amount"].sum()

monthly_chart = monthly_chart.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 5))

plt.bar(monthly_order, monthly_chart.values)

plt.title("Monthly Expense Analysis")
plt.xlabel("Month")
plt.ylabel("Total Expenses (INR)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visualizations/monthly_expenses.png")
plt.show()




# 7. Category-wise Horizontal Bar Chart

category_chart = df.groupby("Category")["Amount"].sum().sort_values()

colors = sns.color_palette("Set2", len(category_chart))

plt.figure(figsize=(10, 6))

plt.barh(category_chart.index, category_chart.values, color=colors)

plt.title("Category-wise Expense Analysis")
plt.xlabel("Total Expenses (INR)")
plt.ylabel("Categories")

plt.tight_layout()
plt.savefig("visualizations/category_expenses.png")
plt.show()



# 8. Payment Method Donut Chart

payment_chart = df.groupby("Payment_Method")["Amount"].sum()

colors = sns.color_palette("pastel", len(payment_chart))

plt.figure(figsize=(8, 8))

plt.pie(
    payment_chart.values,
    labels=payment_chart.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)

plt.title("Payment Method Expense Distribution")

plt.tight_layout()
plt.savefig("visualizations/payment_methods.png")
plt.show()



# 9. Daily Expense Line Chart

daily_chart = df.groupby("Date")["Amount"].sum().sort_index()

plt.figure(figsize=(12, 6))

plt.plot(
    daily_chart.index,
    daily_chart.values,
    color="purple",
    linewidth=2,
    marker="o",
    markersize=3
)

plt.title("Daily Expense Trend", fontsize=15)
plt.xlabel("Date")
plt.ylabel("Total Expenses (INR)")

plt.grid(True, linestyle="--", alpha=0.4)
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visualizations/daily_expenses.png")
plt.show()



# 10. Expense Distribution Box Plot

plt.figure(figsize=(12, 6))

sns.boxplot(
    data=df,
    x="Category",
    y="Amount",
    color="lightseagreen"
)

plt.title("Expense Distribution by Category", fontsize=15)
plt.xlabel("Expense Category")
plt.ylabel("Transaction Amount (INR)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("visualizations/expense_boxplot.png")
plt.show()




# 11. Monthly Daily Spending Heatmap

df["Day"] = df["Date"].dt.day
df["Month_Number"] = df["Date"].dt.month

heatmap_data = df.pivot_table(
    index="Day",
    columns="Month_Number",
    values="Amount",
    aggfunc="sum",
    fill_value=0
)

plt.figure(figsize=(14, 8))

sns.heatmap(
    heatmap_data,
    cmap="YlOrRd",
    linewidths=0.5,
    linecolor="white"
)

plt.title("Daily Spending Heatmap", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Day of Month")

plt.xticks(
    ticks=range(12),
    labels=[
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]
)

plt.tight_layout()
plt.savefig("visualizations/spending_heatmap.png")
plt.show()
