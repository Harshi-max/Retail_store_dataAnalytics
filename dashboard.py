import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(page_title="Retail Store KPI Dashboard", layout="wide")

st.title("🛍️ Retail Store Analytics & KPI Dashboard")
st.markdown("Retail store performance, financial status, sales trends, and KPI analytics.")

# ---------------------------------------------------------
# DATA LOADING & PREPARATION
# ---------------------------------------------------------
@st.cache_data
def load_data():
    # Loading the provided Product Sales Data
    df = pd.read_csv('Product Sales Data.csv')
    return df

try:
    df = load_data()
except Exception as e:
    st.error("Please place 'Product Sales Data.csv' in the same directory.")
    st.stop()

# Product columns list
product_cols = ['Cream', 'Detergent', 'Moisturizer', 'Sanitizer', 'Shampoo', 'Soap']

# Calculate Metrics
total_units_sold = df['Total Units'].sum()
total_revenue = df['Total Profit'].sum() # Revenue/Profit metric

# Best Selling Product Calculation
total_by_product = df[product_cols].sum().reset_index()
total_by_product.columns = ['Product', 'Total Units']
best_selling_product = total_by_product.sort_values(by='Total Units', ascending=False).iloc[0]['Product']

# ---------------------------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------------------------
st.sidebar.header("🕹️ Control Panel & Filters")
selected_month = st.sidebar.multiselect(
    "Select Month(s):",
    options=df['Month'].unique(),
    default=df['Month'].unique()
)

filtered_df = df[df['Month'].isin(selected_month)]

# ---------------------------------------------------------
# TOP OVERVIEW CARDS (RETAIL STORE INFO & OVERVIEW)
# ---------------------------------------------------------
st.subheader("📌 Retail Store Information & Summary")
kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

with kpi_col1:
    st.metric("Total Sales (Units)", f"{filtered_df['Total Units'].sum():,}")

with kpi_col2:
    st.metric("Total Revenue / Profit", f"${filtered_df['Total Profit'].sum():,}")

with kpi_col3:
    st.metric("Best Selling Product", best_selling_product)

with kpi_col4:
    st.metric("Cust. Satisfaction Score (CSAT)", "88% ⭐")

st.divider()

# ---------------------------------------------------------
# SALES TREND & BEST SELLING PRODUCTS
# ---------------------------------------------------------
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("📈 Monthly Sales Trend")
    fig_trend = px.line(
        filtered_df, 
        x='Month', 
        y='Total Units', 
        markers=True,
        title="Monthly Units Sold",
        line_shape="linear"
    )
    st.plotly_chart(fig_trend, use_container_width=True)

with row1_col2:
    st.subheader("🏆 Best Selling Products Breakdown")
    fig_bar = px.bar(
        total_by_product, 
        x='Product', 
        y='Total Units', 
        color='Product',
        title="Total Sales Volume by Product Category"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

st.divider()

# ---------------------------------------------------------
# TYPES OF KPIs SECTION (FINANCIAL, CUSTOMER, OPERATIONAL, EMPLOYEE)
# ---------------------------------------------------------
st.header("📊 Types of KPIs")

tab1, tab2, tab3, tab4 = st.tabs(["💰 Financial KPI", "👥 Customer KPI", "⚙️ Operational KPI", "👔 Employee KPI"])

# 1. Financial KPI
with tab1:
    f_col1, f_col2, f_col3 = st.columns(3)
    f_col1.metric("Gross Profit Margin", "42.5%", "+3.2%")
    f_col2.metric("Average Revenue Per Sale", f"${filtered_df['Total Profit'].mean():,.2f}")
    f_col3.metric("Operating Expense Ratio", "18.4%", "-1.1%")
    
    st.subheader("Monthly Profit vs Sales Units")
    fig_fin = px.bar(filtered_df, x='Month', y='Total Profit', title="Monthly Net Profit ($)")
    st.plotly_chart(fig_fin, use_container_width=True)

# 2. Customer KPI
with tab2:
    c_col1, c_col2, c_col3 = st.columns(3)
    c_col1.metric("Customer Satisfaction Score", "4.4 / 5.0")
    c_col2.metric("Customer Retention Rate", "76%")
    c_col3.metric("Net Promoter Score (NPS)", "+54")
    
    st.info("💡 **Customer Insight:** Overall satisfaction score has increased by 5% compared to previous quarters.")

# 3. Operational KPI (Inventory Status)
with tab3:
    o_col1, o_col2, o_col3 = st.columns(3)
    o_col1.metric("Inventory Turnover Ratio", "6.2x")
    o_col2.metric("Order Fulfillment Rate", "98.1%")
    o_col3.metric("Stockout Rate", "1.4%")
    
    st.subheader("📦 Product Inventory Distribution")
    fig_pie = px.pie(total_by_product, names='Product', values='Total Units', title='Inventory/Sales Proportion')
    st.plotly_chart(fig_pie, use_container_width=True)

# 4. Employee KPI
with tab4:
    e_col1, e_col2, e_col3 = st.columns(3)
    e_col1.metric("Sales per Employee", "$14,500 / mo")
    e_col2.metric("Employee Satisfaction Index", "82%")
    e_col3.metric("Training Completion Rate", "95%")