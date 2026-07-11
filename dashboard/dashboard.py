import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Base project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
df = pd.read_csv(
    BASE_DIR / "data" / "cleaned" / "clean_superstore.csv"
)
# Sidebar
st.sidebar.title("Filters")

regions = df["region"].unique()

selected_region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + list(regions)
)
if selected_region != "All":
    filtered_df = df[df["region"] == selected_region]
else:
    filtered_df = df.copy()
categories = filtered_df["category"].unique()

selected_category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + list(categories)
)
if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["category"] == selected_category
    ]
segments = filtered_df["segment"].unique()

selected_segment = st.sidebar.selectbox(
    "Select Segment",
    ["All"] + list(segments)
)

if selected_segment != "All":
    filtered_df = filtered_df[
        filtered_df["segment"] == selected_segment
    ]

# Dashboard Title
st.title("Retail Business Intelligence Dashboard")

# KPI Cards
total_sales = filtered_df["sales"].sum()
total_profit = filtered_df["profit"].sum()
total_orders = len(filtered_df)

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", total_orders)

st.subheader("Sales by Category")

sales_category = filtered_df.groupby("category")["sales"].sum().reset_index()

fig = px.bar(
    sales_category,
    x="category",
    y="sales",
    color="category",
    title="Sales by Category"
)

st.plotly_chart(fig)

st.markdown("---")

st.subheader("Profit by Category")

profit_category = (
    filtered_df.groupby("category")["profit"]
    .sum()
    .reset_index()
)

fig2 = px.bar(
    profit_category,
    x="category",
    y="profit",
    color="category",
    title="Profit by Category"
)

st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

st.subheader("Sales by Region")

region_sales = (
    filtered_df.groupby("region")["sales"]
    .sum()
    .reset_index()
)

fig3 = px.pie(
    region_sales,
    values="sales",
    names="region",
    title="Sales Distribution by Region"
)

st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

st.subheader("Top 10 States by Sales")

top_states = (
    filtered_df.groupby("state")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig4 = px.bar(
    top_states,
    x="state",
    y="sales",
    color="sales",
    title="Top 10 States by Sales"
)

st.plotly_chart(fig4, use_container_width=True)

st.markdown("---")

st.subheader("Discount vs Profit")

fig5 = px.scatter(
    filtered_df,
    x="discount",
    y="profit",
    color="category",
    hover_data=["state", "sub_category"],
    title="Discount vs Profit"
)

st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")

st.subheader("Monthly Sales Trend")

monthly_sales = (
    filtered_df.groupby("ship_mode")["sales"]
    .sum()
    .reset_index()
)

fig6 = px.line(
    monthly_sales,
    x="ship_mode",
    y="sales",
    markers=True,
    title="Sales Trend"
)

st.plotly_chart(fig6, use_container_width=True)

st.markdown("---")

st.subheader("Top 10 Sub-Categories")

top_sub = (
    filtered_df.groupby("sub_category")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig7 = px.bar(
    top_sub,
    x="sub_category",
    y="sales",
    color="sales",
    title="Top 10 Sub-Categories"
)

st.plotly_chart(fig7, use_container_width=True)

st.markdown("---")

st.subheader("Top 10 Loss-Making Sub-Categories")

loss = (
    filtered_df.groupby("sub_category")["profit"]
    .sum()
    .sort_values()
    .head(10)
    .reset_index()
)

fig8 = px.bar(
    loss,
    x="sub_category",
    y="profit",
    color="profit",
    title="Top 10 Loss-Making Sub-Categories"
)

st.plotly_chart(fig8, use_container_width=True)

st.markdown("---")

st.subheader("Download Filtered Data")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="filtered_superstore.csv",
    mime="text/csv"
)

st.markdown("---")

st.subheader("Summary Statistics")

st.dataframe(filtered_df.describe())