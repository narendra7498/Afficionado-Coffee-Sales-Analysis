import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -----------------------------
# Load Dataset
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "Feature_Engineered_Coffee_Data.xlsx"

@st.cache_data
def load_data():
    try:
        df = pd.read_excel(DATA_PATH)
        return df
    except Exception as e:
        st.error(f"❌ Error Loading Dataset: {e}")
        return pd.DataFrame()

df = load_data()


if df.empty:
    st.stop()

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="☕ Afficionado Coffee Dashboard",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------
# Custom CSS
# -------------------------------------------------

st.markdown("""
<style>

.stApp{
    background-color:#0E1117;
}

[data-testid="stSidebar"]{
    background-color:#1F2937;
}

h1{
    color:#FFD700;
    text-align:center;
    font-weight:bold;
}

h2,h3,h4{
    color:white;
}

div[data-testid="metric-container"]{
    background-color:#1F2937;
    border:1px solid #3A3A3A;
    border-radius:12px;
    padding:18px;
    box-shadow:0px 4px 10px rgba(0,0,0,.35);
}

footer{
    visibility:hidden;
}

#MainMenu{
    visibility:hidden;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# Dashboard Header
# -------------------------------------------------

st.markdown("""
<h1>☕ Afficionado Coffee Roasters</h1>

<h3 style="text-align:center;color:#D3D3D3;">
Sales Trend & Time-Based Performance Analysis Dashboard
</h3>

<p style="text-align:center;color:#AAAAAA;font-size:18px;">
Interactive Business Intelligence Dashboard for Coffee Shop Sales Analytics
</p>

<hr>
""", unsafe_allow_html=True)

# -------------------------------------------------
# Load Dataset
# -------------------------------------------------

@st.cache_data
def load_data():

    try:

        df = pd.read_excel(
          "data/Feature_Engineered_Coffee_Data.xlsx"
    )

        return df

    except Exception as e:

        st.error(f"Error Loading Dataset : {e}")

        return pd.DataFrame()


df = load_data()

# -------------------------------------------------
# Check Dataset
# -------------------------------------------------

if df.empty:

    st.stop()

# -------------------------------------------------
# Sidebar Filters
# -------------------------------------------------

st.sidebar.header("📊 Dashboard Filters")

store = st.sidebar.multiselect(

    "🏪 Store Location",

    options=sorted(df["store_location"].unique()),

    default=sorted(df["store_location"].unique())

)

category = st.sidebar.multiselect(

    "☕ Product Category",

    options=sorted(df["product_category"].unique()),

    default=sorted(df["product_category"].unique())

)

time_bucket = st.sidebar.multiselect(

    "🕒 Time Bucket",

    options=sorted(df["Time_Bucket"].unique()),

    default=sorted(df["Time_Bucket"].unique())

)

hour_range = st.sidebar.slider(

    "⏰ Hour Range",

    min_value=int(df["Hour"].min()),

    max_value=int(df["Hour"].max()),

    value=(

        int(df["Hour"].min()),

        int(df["Hour"].max())

    )

)

# -------------------------------------------------
# Filter Data
# -------------------------------------------------

filtered_df = df[

    (df["store_location"].isin(store)) &
    (df["product_category"].isin(category)) &
    (df["Time_Bucket"].isin(time_bucket)) &
    (df["Hour"] >= hour_range[0]) &
    (df["Hour"] <= hour_range[1])

]

# -------------------------------------------------
# Sidebar Summary
# -------------------------------------------------

st.sidebar.markdown("---")

st.sidebar.success(
    f"Records : {len(filtered_df):,}"
)

st.sidebar.info(
    f"Revenue : ${filtered_df['Revenue'].sum():,.2f}"
)

st.sidebar.info(
    f"Transactions : {filtered_df['transaction_id'].nunique():,}"
)

# -------------------------------------------------
# KPI Cards
# -------------------------------------------------

total_revenue = filtered_df["Revenue"].sum()

transactions = filtered_df["transaction_id"].nunique()

quantity = filtered_df["transaction_qty"].sum()

avg_revenue = filtered_df["Revenue"].mean()

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "💰 Revenue",
    f"${total_revenue:,.2f}"
)

col2.metric(
    "🛒 Transactions",
    f"{transactions:,}"
)

col3.metric(
    "📦 Quantity Sold",
    f"{quantity:,}"
)

col4.metric(
    "📈 Avg Revenue",
    f"${avg_revenue:.2f}"
)

st.markdown("---")
# --------------------------------------------------
# Revenue by Store Location
# -------------------------------------------------

st.markdown("---")

st.subheader("🏪 Revenue by Store Location")

store_sales = (
    filtered_df.groupby("store_location")["Revenue"]
    .sum()
    .reset_index()
)

fig = px.bar(
    store_sales,
    x="store_location",
    y="Revenue",
    color="Revenue",
    text_auto=".2s",
    title="Revenue by Store Location",
    color_continuous_scale="Blues"
)

fig.update_layout(
    xaxis_title="Store Location",
    yaxis_title="Revenue ($)",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# Revenue by Product Category
# -------------------------------------------------

st.markdown("---")

st.subheader("☕ Revenue by Product Category")

category_sales = (
    filtered_df.groupby("product_category")["Revenue"]
    .sum()
    .reset_index()
)

fig = px.bar(
    category_sales,
    x="product_category",
    y="Revenue",
    color="Revenue",
    text_auto=".2s",
    title="Revenue by Product Category",
    color_continuous_scale="Viridis"
)

fig.update_layout(
    xaxis_title="Product Category",
    yaxis_title="Revenue ($)",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# Hourly Revenue Trend (Line Chart)
# -------------------------------------------------

st.markdown("---")

st.subheader("📈 Hourly Revenue Trend")

hourly_sales = (
    filtered_df.groupby("Hour")["Revenue"]
    .sum()
    .reset_index()
)

fig = px.line(
    hourly_sales,
    x="Hour",
    y="Revenue",
    markers=True,
    title="Hourly Revenue Trend"
)

fig.update_traces(
    line=dict(width=4),
    marker=dict(size=8)
)

fig.update_layout(
    template="plotly_dark",
    xaxis_title="Hour of Day",
    yaxis_title="Revenue ($)",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

#-------------------------------------------------
# Revenue Distribution by Time Bucket
# -------------------------------------------------

st.markdown("---")

st.subheader("🕒 Revenue Distribution by Time Bucket")

bucket_sales = (
    filtered_df.groupby("Time_Bucket")["Revenue"]
    .sum()
    .reset_index()
)

fig = px.pie(
    bucket_sales,
    names="Time_Bucket",
    values="Revenue",
    hole=0.50,
    title="Revenue Share by Time Bucket",
    color_discrete_sequence=px.colors.qualitative.Set2
)

fig.update_traces(
    textposition="inside",
    textinfo="percent+label"
)

fig.update_layout(
    template="plotly_dark",
    legend_title="Time Bucket"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# Top 10 Best-Selling Product Types
# -------------------------------------------------

st.markdown("---")

st.subheader("🏆 Top 10 Best-Selling Product Types")

top_products = (
    filtered_df.groupby("product_type")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    top_products,
    x="Revenue",
    y="product_type",
    orientation="h",
    color="Revenue",
    text_auto=".2s",
    title="Top 10 Product Types by Revenue",
    color_continuous_scale="Turbo"
)

fig.update_layout(
    template="plotly_dark",
    xaxis_title="Revenue ($)",
    yaxis_title="Product Type",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# Revenue Heatmap
# -------------------------------------------------

st.markdown("---")

st.subheader("🔥 Revenue Heatmap (Store × Hour)")

heatmap_data = filtered_df.pivot_table(
    values="Revenue",
    index="store_location",
    columns="Hour",
    aggfunc="sum",
    fill_value=0
)

fig = px.imshow(
    heatmap_data,
    text_auto=".0f",
    color_continuous_scale="YlOrRd",
    aspect="auto",
    title="Revenue Heatmap by Store and Hour"
)

fig.update_layout(
    template="plotly_dark",
    xaxis_title="Hour of Day",
    yaxis_title="Store Location"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# Quantity Sold by Store Location
# -------------------------------------------------

st.markdown("---")

st.subheader("📦 Quantity Sold by Store Location")

store_qty = (
    filtered_df.groupby("store_location")["transaction_qty"]
    .sum()
    .reset_index()
)

fig = px.bar(
    store_qty,
    x="store_location",
    y="transaction_qty",
    color="transaction_qty",
    text_auto=True,
    title="Quantity Sold by Store Location",
    color_continuous_scale="Greens"
)

fig.update_layout(
    template="plotly_dark",
    xaxis_title="Store Location",
    yaxis_title="Quantity Sold"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# Product Category Distribution
# -------------------------------------------------

st.markdown("---")

st.subheader("🥧 Product Category Distribution")

category_share = (
    filtered_df.groupby("product_category")["Revenue"]
    .sum()
    .reset_index()
)

fig = px.pie(
    category_share,
    names="product_category",
    values="Revenue",
    hole=0.45,
    title="Revenue Distribution by Product Category",
    color_discrete_sequence=px.colors.qualitative.Set3
)

fig.update_traces(
    textposition="inside",
    textinfo="percent+label"
)

fig.update_layout(
    template="plotly_dark",
    legend_title="Product Category"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# Top 10 Product Details by Revenue
# -------------------------------------------------

st.markdown("---")

st.subheader("🏆 Top 10 Product Details by Revenue")

top_details = (
    filtered_df.groupby("product_detail")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    top_details,
    x="Revenue",
    y="product_detail",
    orientation="h",
    color="Revenue",
    text_auto=".2s",
    title="Top 10 Product Details",
    color_continuous_scale="Turbo"
)

fig.update_layout(
    template="plotly_dark",
    xaxis_title="Revenue ($)",
    yaxis_title="Product Detail",
    yaxis=dict(categoryorder="total ascending")
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# Dataset Preview & Download
# -------------------------------------------------

st.markdown("---")

st.subheader("📄 Filtered Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Dataset (CSV)",
    data=csv,
    file_name="Afficionado_Coffee_Filtered_Data.csv",
    mime="text/csv"
)

# -------------------------------------------------
# Business Insights
# -------------------------------------------------

st.markdown("---")

st.subheader("📌 Business Insights")

# Best Performing Store
best_store = (
    filtered_df.groupby("store_location")["Revenue"]
    .sum()
    .idxmax()
)

best_store_revenue = (
    filtered_df.groupby("store_location")["Revenue"]
    .sum()
    .max()
)

# Best Product Category
best_category = (
    filtered_df.groupby("product_category")["Revenue"]
    .sum()
    .idxmax()
)

best_category_revenue = (
    filtered_df.groupby("product_category")["Revenue"]
    .sum()
    .max()
)

# Best Product Type
best_product = (
    filtered_df.groupby("product_type")["Revenue"]
    .sum()
    .idxmax()
)

# Peak Sales Hour
peak_hour = (
    filtered_df.groupby("Hour")["Revenue"]
    .sum()
    .idxmax()
)

# Display Insights
col1, col2 = st.columns(2)

with col1:
    st.success(
        f"🏪 Best Performing Store\n\n"
        f"**{best_store}**\n\n"
        f"Revenue: **${best_store_revenue:,.2f}**"
    )

    st.info(
        f"☕ Best Product Category\n\n"
        f"**{best_category}**\n\n"
        f"Revenue: **${best_category_revenue:,.2f}**"
    )

with col2:
    st.warning(
        f"⭐ Best Selling Product Type\n\n"
        f"**{best_product}**"
    )

    st.error(
        f"🕒 Peak Sales Hour\n\n"
        f"**{peak_hour}:00 Hours**"
    )


# -------------------------------------------------
# Developer Information
# -------------------------------------------------

st.markdown("---")

st.markdown(
"""
<div style="text-align:center;">

<h2>👨‍💻 Developer</h2>

<h3>Narendra Maroti Harale</h3>

<p><b>B.Tech (Computer Science & Engineering)</b></p>

<p>📊 Data Analyst | 📈 Business Analyst</p>
<br>
<p>
📧 <b>Email:</b><br>
narendraharale95@gmail.com
</p>

<p>
💼 <b>LinkedIn</b><br>
<a href="https://www.linkedin.com/in/narendra-harale-88554228a/" target="_blank">
https://www.linkedin.com/in/narendra-harale-88554228a/
</a>
</p>

<p>
💻 <b>GitHub</b><br>
<a href="https://github.com/narendra7498" target="_blank">
https://github.com/narendra7498
</a>
</p>

</div>
""",
unsafe_allow_html=True
)

#  -------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#A9A9A9; font-size:15px; padding:10px;">

    © 2026 <b>Narendra Maroti Harale</b> | Afficionado Coffee Dashboard

    <br><br>
    Developed using ❤️ Python • Pandas • Plotly • Streamlit

    </div>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------
# Footer
# --------------------------------------------------------------
