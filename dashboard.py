import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

st.title("📊 Market Entry Strategy Dashboard")

file = st.file_uploader("Upload Sales CSV", type=["csv"])

if file:
    df = pd.read_csv(file)

    # -------------------
    # Filters
    # -------------------
    region = st.selectbox("Select Region", ["All"] + list(df["Region"].unique()))
    item = st.selectbox("Select Item Type", ["All"] + list(df["Item Type"].unique()))

    if region != "All":
        df = df[df["Region"] == region]

    if item != "All":
        df = df[df["Item Type"] == item]

    # -------------------
    # KPIs
    # -------------------
    revenue = df["Total Revenue"].sum()
    profit = df["Total Profit"].sum()
    orders = len(df)

    c1, c2, c3 = st.columns(3)

    c1.metric("💰 Total Revenue", f"${revenue:,.0f}")
    c2.metric("📈 Total Profit", f"${profit:,.0f}")
    c3.metric("🧾 Orders", orders)

    st.divider()

    # -------------------
    # Charts
    # -------------------
    st.subheader("Revenue by Region")
    region_sales = df.groupby("Region")["Total Revenue"].sum()
    st.bar_chart(region_sales)

    st.subheader("Profit by Item Type")
    item_profit = df.groupby("Item Type")["Total Profit"].sum()
    st.bar_chart(item_profit)

    # -------------------
    # Executive Summary
    # -------------------
    top_region = region_sales.idxmax()

    st.divider()
    st.subheader("📌 Executive Summary")

    st.success(
        f"""
        • Highest revenue region: **{top_region}**  
        • Total profit: **${profit:,.0f}**  
        👉 Recommendation: Focus marketing and expansion in **{top_region}**
        """
    )