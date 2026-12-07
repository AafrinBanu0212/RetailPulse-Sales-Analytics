
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="RetailPulse | Sales Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #101827;
    color: #F1F5F9;
}
[data-testid="stSidebar"] {
    background: #19263A;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
h1, h2, h3 {
    color: #F1F5F9 !important;
}
p, label {
    color: #CBD5E1;
}
div[data-testid="stMetric"] {
    background: #19263A;
    border: 1px solid #2D405B;
    padding: 20px;
    border-radius: 14px;
}
div[data-testid="stMetricValue"] {
    color: #60A5FA;
}
div[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}
div[data-testid="stMetricDelta"] {
    color: #24C99A;
}
[data-testid="stDataFrame"] {
    border: 1px solid #2D405B;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATABASE ----------------
@st.cache_data
def load_data():
    conn = sqlite3.connect("database/retailpulse.db")
    data = pd.read_sql_query("SELECT * FROM sales", conn)
    conn.close()

    data["Order_Date"] = pd.to_datetime(data["Order_Date"])
    return data

try:
    df = load_data()
except Exception as e:
    st.error(f"Database loading failed: {e}")
    st.info("Please run: python analysis.py and python database.py")
    st.stop()

if df.empty:
    st.warning("No sales data found in the database.")
    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 RetailPulse")
st.sidebar.caption("RETAIL BUSINESS INTELLIGENCE")
st.sidebar.divider()

st.sidebar.subheader("Dashboard Filters")

min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

categories = sorted(df["Category"].unique())
selected_categories = st.sidebar.multiselect(
    "Product Categories",
    categories,
    default=categories
)

regions = sorted(df["Region"].unique())
selected_regions = st.sidebar.multiselect(
    "Select Regions",
    regions,
    default=regions
)

st.sidebar.divider()
st.sidebar.caption("Powered by Python • Pandas • SQL • Plotly")

# ---------------- FILTER DATA ----------------
if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered_df = df[
    (df["Order_Date"].dt.date >= start_date) &
    (df["Order_Date"].dt.date <= end_date) &
    (df["Category"].isin(selected_categories)) &
    (df["Region"].isin(selected_regions))
].copy()

if filtered_df.empty:
    st.warning("No records match your selected filters.")
    st.stop()

# ---------------- HEADER ----------------
st.title("RetailPulse Dashboard")
st.markdown(
    "### Retail Sales Intelligence & Performance Analytics"
)
st.caption(
    f"Reporting Period: {start_date} to {end_date} "
    f"| {len(filtered_df):,} records"
)

st.divider()

# ---------------- KPI CALCULATIONS ----------------
total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue else 0
)


# ---------------- KPI CARDS ----------------
st.subheader("Business Overview")

# Indian Currency Formatting
def format_inr(value):
    value = float(value)

    if abs(value) >= 10000000:
        return f"₹{value / 10000000:.2f} Cr"

    elif abs(value) >= 100000:
        return f"₹{value / 100000:.2f} L"

    else:
        return f"₹{value:,.0f}"


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💰 Total Revenue",
    format_inr(total_revenue)
)

col2.metric(
    "📈 Total Profit",
    format_inr(total_profit)
)

col3.metric(
    "📦 Total Orders",
    f"{total_orders:,}"
)

col4.metric(
    "🎯 Profit Margin",
    f"{profit_margin:.2f}%"
)

st.divider()




# ---------------- MONTHLY REVENUE ----------------
st.subheader("📈 Monthly Revenue Trend")

monthly = (
    filtered_df
    .set_index("Order_Date")
    .resample("MS")["Revenue"]
    .sum()
    .reset_index()
)

fig_monthly = px.line(
    monthly,
    x="Order_Date",
    y="Revenue",
    markers=True,
    template="plotly_dark",
    color_discrete_sequence=["#3987FF"],
    labels={
        "Order_Date": "Month",
        "Revenue": "Revenue (₹)"
    }
)

fig_monthly.update_layout(
    paper_bgcolor="#101827",
    plot_bgcolor="#101827",
    font_color="#F1F5F9",
    margin=dict(l=10, r=10, t=20, b=10)
)

fig_monthly.update_traces(line=dict(width=3))

st.plotly_chart(fig_monthly, use_container_width=True)

# ---------------- CATEGORY & REGION ----------------
left, right = st.columns(2)

with left:
    st.subheader("Category Performance")

    category_data = (
        filtered_df.groupby("Category")["Revenue"]
        .sum()
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )

    fig_category = px.bar(
        category_data,
        x="Category",
        y="Revenue",
        color="Category",
        template="plotly_dark",
        color_discrete_sequence=[
            "#3987FF", "#24C99A", "#A78BFA", "#F59E0B"
        ],
        labels={"Revenue": "Revenue (₹)"}
    )

    fig_category.update_layout(
        paper_bgcolor="#101827",
        plot_bgcolor="#101827",
        showlegend=False
    )

    st.plotly_chart(fig_category, use_container_width=True)

with right:
    st.subheader("Regional Profit Analysis")

    region_data = (
        filtered_df.groupby("Region")["Profit"]
        .sum()
        .reset_index()
        .sort_values("Profit", ascending=True)
    )

    fig_region = px.bar(
        region_data,
        x="Profit",
        y="Region",
        orientation="h",
        color="Region",
        template="plotly_dark",
        color_discrete_sequence=[
            "#24C99A", "#3987FF", "#A78BFA", "#F59E0B"
        ],
        labels={"Profit": "Profit (₹)"}
    )

    fig_region.update_layout(
        paper_bgcolor="#101827",
        plot_bgcolor="#101827",
        showlegend=False
    )

    st.plotly_chart(fig_region, use_container_width=True)

st.divider()


# ---------------- TOP PRODUCTS ----------------
st.subheader("🏆 Top 5 Best-Selling Products")

top_products = (
    filtered_df.groupby("Product")
    .agg(
        Units_Sold=("Quantity", "sum"),
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
    .sort_values("Units_Sold", ascending=False)
    .head(5)
)

# Format Revenue and Profit in Indian currency
top_products["Revenue"] = top_products["Revenue"].apply(format_inr)
top_products["Profit"] = top_products["Profit"].apply(format_inr)

st.dataframe(
    top_products,
    use_container_width=True,
    hide_index=True
)


# ---------------- BUSINESS INSIGHTS ----------------
st.divider()
st.subheader("💡 Business Insights")

best_category = category_data.iloc[0]
best_region = (
    filtered_df.groupby("Region")["Profit"]
    .sum()
    .idxmax()
)

best_product = (
    filtered_df.groupby("Product")["Quantity"]
    .sum()
    .idxmax()
)

insight1, insight2, insight3 = st.columns(3)

insight1.info(
    f"**Top Revenue Category**\n\n"
    f"{best_category['Category']}\n\n"
    f"Revenue: ₹{best_category['Revenue']:,.0f}"
)

insight2.success(
    f"**Most Profitable Region**\n\n"
    f"{best_region}"
)

insight3.warning(
    f"**Best-Selling Product**\n\n"
    f"{best_product}"
)

# ---------------- DATA TABLE ----------------
with st.expander("View Detailed Sales Records"):
    st.dataframe(
        filtered_df.sort_values(
            "Order_Date",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

st.divider()

st.caption(
    "RetailPulse | Sales Analytics Dashboard | "
    "Developed using Python, SQL, Pandas & Plotly"
)
