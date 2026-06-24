import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Retail Supply Chain Analytics",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main-title{
    font-size:42px;
    font-weight:700;
}

.subtitle{
    color:gray;
    font-size:18px;
}

div[data-testid="metric-container"]{
    border:1px solid #2E2E2E;
    border-radius:15px;
    padding:15px;
    background-color:#111111;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/processed/cleaned_retail_supply_chain.csv"
    )

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    return df


df = load_data()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Filters")

regions = st.sidebar.multiselect(
    "Region",
    sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

categories = st.sidebar.multiselect(
    "Category",
    sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

segments = st.sidebar.multiselect(
    "Segment",
    sorted(df["Segment"].unique()),
    default=sorted(df["Segment"].unique())
)

ship_modes = st.sidebar.multiselect(
    "Ship Mode",
    sorted(df["Ship Mode"].unique()),
    default=sorted(df["Ship Mode"].unique())
)

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories)) &
    (df["Segment"].isin(segments)) &
    (df["Ship Mode"].isin(ship_modes))
]

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">Retail Supply Chain Analytics Platform</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Enterprise Business Intelligence Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown("---")

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()

profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales != 0 else 0
)

return_rate = (
    (filtered_df["Returned"] == "Yes").mean() * 100
    if len(filtered_df) > 0 else 0
)

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Revenue",
    f"${total_sales:,.0f}"
)

col2.metric(
    "Profit",
    f"${total_profit:,.0f}"
)

col3.metric(
    "Orders",
    f"{total_orders:,}"
)

col4.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

col5.metric(
    "Return Rate",
    f"{return_rate:.2f}%"
)

st.markdown("---")

# --------------------------------------------------
# TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Executive Overview",
    "Customer Intelligence",
    "Geographic Intelligence",
    "Operations Center",
    "Forecast Lab"
])

# --------------------------------------------------
# EXECUTIVE OVERVIEW
# --------------------------------------------------

with tab1:

    monthly_sales = (
        filtered_df
        .groupby(filtered_df["Order Date"].dt.to_period("M"))["Sales"]
        .sum()
        .reset_index()
    )

    monthly_sales["Order Date"] = monthly_sales["Order Date"].astype(str)

    fig = px.line(
        monthly_sales,
        x="Order Date",
        y="Sales",
        title="Monthly Sales Trend"
    )

    st.plotly_chart(fig, width="stretch")

    c1, c2 = st.columns(2)

    with c1:
        sales_by_category = (
            filtered_df
            .groupby("Category")["Sales"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            sales_by_category,
            x="Category",
            y="Sales",
            title="Sales by Category"
        )

        st.plotly_chart(fig, width="stretch")

    with c2:
        profit_by_category = (
            filtered_df
            .groupby("Category")["Profit"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            profit_by_category,
            x="Category",
            y="Profit",
            title="Profit by Category"
        )

        st.plotly_chart(fig, width="stretch")

# --------------------------------------------------
# CUSTOMER INTELLIGENCE
# --------------------------------------------------

with tab2:

    top_customers = (
        filtered_df
        .groupby("Customer Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top_customers,
        x="Sales",
        y="Customer Name",
        orientation="h",
        title="Top 10 Customers"
    )

    st.plotly_chart(fig, width="stretch")

# --------------------------------------------------
# GEOGRAPHIC INTELLIGENCE
# --------------------------------------------------

with tab3:

    top_states = (
        filtered_df
        .groupby("State")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top_states,
        x="State",
        y="Sales",
        title="Top States by Sales"
    )

    st.plotly_chart(fig, width="stretch")

# --------------------------------------------------
# OPERATIONS CENTER
# --------------------------------------------------

with tab4:

    fig = px.scatter(
        filtered_df,
        x="Discount",
        y="Profit",
        size="Sales",
        color="Category",
        title="Discount vs Profit"
    )

    st.plotly_chart(fig, width="stretch")

# --------------------------------------------------
# FORECAST LAB
# --------------------------------------------------

with tab5:

    try:

        forecast_df = pd.read_csv(
            "data/processed/forecast_output.csv"
        )

        fig = px.line(
            forecast_df,
            x="Order Date",
            y=["Sales", "Forecast"],
            title="Actual vs Forecast Sales"
        )

        st.plotly_chart(fig, width="stretch")

    except:
        st.warning(
            "forecast_output.csv not found."
        )