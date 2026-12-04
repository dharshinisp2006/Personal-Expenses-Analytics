
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Personal Expense Analytics",
    page_icon="💰",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0B1120, #111827);
    color: #F8FAFC;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #1E293B, #263449);
    border: 1px solid #334155;
    padding: 20px;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}

div[data-testid="stPlotlyChart"] {
    background-color: #172033;
    border-radius: 12px;
    padding: 8px;
}

hr {
    border-color: #334155;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv(
        "datasets/processed/cleaned_expenses.csv"
    )
    data["Date"] = pd.to_datetime(data["Date"])
    data["Month"] = data["Date"].dt.month_name()
    data["Month_Number"] = data["Date"].dt.month
    return data

df = load_data()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("💰 PERSONAL EXPENSE ANALYTICS")

st.markdown(
    "##### Smart Financial Insights | Spending Analysis | Data Visualization"
)

st.markdown(
    "Explore your financial behaviour through interactive analytics."
)

st.divider()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("⚙️ Dashboard Filters")
st.sidebar.caption("Customize your expense analysis")

month_options = ["All"] + list(
    df.sort_values("Month_Number")["Month"].unique()
)

category_options = ["All"] + sorted(
    df["Category"].unique()
)

payment_options = ["All"] + sorted(
    df["Payment_Method"].unique()
)

selected_month = st.sidebar.selectbox(
    "Select Month",
    month_options
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    category_options
)

selected_payment = st.sidebar.selectbox(
    "Payment Method",
    payment_options
)

# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered_df = df.copy()

if selected_month != "All":
    filtered_df = filtered_df[
        filtered_df["Month"] == selected_month
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

if selected_payment != "All":
    filtered_df = filtered_df[
        filtered_df["Payment_Method"] == selected_payment
    ]

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.subheader("📊 Financial Overview")

total_expense = filtered_df["Amount"].sum()
average_expense = filtered_df["Amount"].mean()
transaction_count = len(filtered_df)
highest_expense = filtered_df["Amount"].max()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Expenses",
    f"₹{total_expense:,.2f}"
)

col2.metric(
    "Average Expense",
    f"₹{average_expense:,.2f}" if transaction_count else "₹0.00"
)

col3.metric(
    "Transactions",
    f"{transaction_count:,}"
)

col4.metric(
    "Highest Transaction",
    f"₹{highest_expense:,.2f}" if transaction_count else "₹0.00"
)

st.divider()

# --------------------------------------------------
# MONTHLY EXPENSE AREA CHART
# --------------------------------------------------

st.subheader("📈 Monthly Spending Trend")

monthly_data = (
    filtered_df.groupby("Month_Number")["Amount"]
    .sum()
    .reset_index()
)

monthly_data["Month"] = monthly_data["Month_Number"].map(
    lambda x: pd.Timestamp(2026, x, 1).strftime("%b")
)

fig_monthly = px.area(
    monthly_data,
    x="Month",
    y="Amount",
    markers=True,
    color_discrete_sequence=["#38BDF8"],
    title="Monthly Expense Overview"
)

fig_monthly.update_layout(
    template="plotly_dark",
    paper_bgcolor="#172033",
    plot_bgcolor="#172033",
    xaxis_title="Month",
    yaxis_title="Expenses (₹)"
)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)

# --------------------------------------------------
# CATEGORY AND PAYMENT ANALYSIS
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("🛍️ Category-wise Expenses")

    category_data = (
        filtered_df.groupby("Category")["Amount"]
        .sum()
        .sort_values()
        .reset_index()
    )

    fig_category = px.bar(
        category_data,
        x="Amount",
        y="Category",
        orientation="h",
        color="Category",
        color_discrete_sequence=px.colors.qualitative.Bold,
        title="Spending by Category"
    )

    fig_category.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172033",
        plot_bgcolor="#172033",
        showlegend=False
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

with col2:
    st.subheader("💳 Payment Distribution")

    payment_data = (
        filtered_df.groupby("Payment_Method")["Amount"]
        .sum()
        .reset_index()
    )

    fig_payment = px.pie(
        payment_data,
        names="Payment_Method",
        values="Amount",
        hole=0.55,
        color_discrete_sequence=[
            "#A78BFA",
            "#38BDF8",
            "#34D399",
            "#FB923C"
        ],
        title="Expenses by Payment Method"
    )

    fig_payment.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172033"
    )

    st.plotly_chart(
        fig_payment,
        use_container_width=True
    )

st.divider()

# --------------------------------------------------
# DAILY SPENDING TREND
# --------------------------------------------------

st.subheader("📅 Daily Spending Analysis")

daily_data = (
    filtered_df.groupby("Date")["Amount"]
    .sum()
    .reset_index()
    .sort_values("Date")
)

fig_daily = px.line(
    daily_data,
    x="Date",
    y="Amount",
    markers=True,
    color_discrete_sequence=["#C084FC"],
    title="Daily Expense Trend"
)

fig_daily.update_traces(line_width=3)

fig_daily.update_layout(
    template="plotly_dark",
    paper_bgcolor="#172033",
    plot_bgcolor="#172033"
)

st.plotly_chart(
    fig_daily,
    use_container_width=True
)

# --------------------------------------------------
# BOX PLOT
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("📦 Expense Distribution")

    fig_box = px.box(
        filtered_df,
        x="Category",
        y="Amount",
        color="Category",
        color_discrete_sequence=px.colors.qualitative.Pastel,
        title="Transaction Distribution by Category"
    )

    fig_box.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172033",
        plot_bgcolor="#172033",
        showlegend=False
    )

    fig_box.update_xaxes(tickangle=45)

    st.plotly_chart(
        fig_box,
        use_container_width=True
    )

# --------------------------------------------------
# SPENDING HEATMAP
# --------------------------------------------------

with col2:
    st.subheader("🔥 Spending Heatmap")

    heatmap_data = filtered_df.pivot_table(
        index=filtered_df["Date"].dt.day,
        columns=filtered_df["Date"].dt.month,
        values="Amount",
        aggfunc="sum",
        fill_value=0
    )

    heatmap_data.columns = [
        pd.Timestamp(2026, month, 1).strftime("%b")
        for month in heatmap_data.columns
    ]

    fig_heatmap = px.imshow(
        heatmap_data,
        color_continuous_scale="YlOrRd",
        aspect="auto",
        labels={
            "x": "Month",
            "y": "Day",
            "color": "Expenses (₹)"
        },
        title="Daily Spending Intensity"
    )

    fig_heatmap.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172033"
    )

    st.plotly_chart(
        fig_heatmap,
        use_container_width=True
    )

st.divider()

# --------------------------------------------------
# AUTOMATIC SPENDING INSIGHTS
# --------------------------------------------------

st.subheader("🧠 Smart Spending Insights")

if not filtered_df.empty:

    category_totals = filtered_df.groupby("Category")["Amount"].sum()
    payment_totals = filtered_df.groupby("Payment_Method")["Amount"].sum()
    month_totals = filtered_df.groupby("Month")["Amount"].sum()

    col1, col2, col3 = st.columns(3)

    col1.info(
        f"🏆 Highest Spending Category: "
        f"**{category_totals.idxmax()}**"
    )

    col2.success(
        f"💳 Most Spending Through: "
        f"**{payment_totals.idxmax()}**"
    )

    col3.warning(
        f"📅 Highest Spending Month: "
        f"**{month_totals.idxmax()}**"
    )

else:
    st.info("No transactions found for the selected filters.")

# --------------------------------------------------
# TRANSACTION TABLE
# --------------------------------------------------

st.divider()

st.subheader("📋 Transaction Details")

search_text = st.text_input(
    "Search transactions by description or category"
)

display_df = filtered_df.copy()

if search_text:
    mask = (
        display_df["Description"].astype(str).str.contains(
            search_text, case=False, na=False
        )
        |
        display_df["Category"].astype(str).str.contains(
            search_text, case=False, na=False
        )
    )
    display_df = display_df[mask]

st.dataframe(
    display_df.sort_values("Date", ascending=False),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Personal Expense Analytics | Built using Python, "
    "Pandas, Plotly and Streamlit"
)





# --------------------------------------------------
# DOWNLOAD ANALYTICS REPORTS
# --------------------------------------------------

st.divider()

st.subheader("📥 Download Expense Reports")

col1, col2 = st.columns(2)

with col1:

    transaction_csv = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📄 Download Transactions CSV",
        data=transaction_csv,
        file_name="expense_transactions.csv",
        mime="text/csv"
    )

with col2:

    summary_data = pd.DataFrame({
        "Metric": [
            "Total Expenses",
            "Average Expense",
            "Total Transactions",
            "Highest Expense"
        ],
        "Value": [
            total_expense,
            average_expense,
            transaction_count,
            highest_expense
        ]
    })

    summary_csv = summary_data.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📊 Download Expense Summary",
        data=summary_csv,
        file_name="expense_summary.csv",
        mime="text/csv"
    )
