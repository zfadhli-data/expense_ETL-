import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# Database Connection Setup
db_config = st.secrets["connections"]["postgresql"]
DATABASE_URL = ("postgresql+psycopg2://postgres:admin@localhost:5432/cleaned_data")
engine = create_engine(DATABASE_URL)

# Load Custom Stylesheet
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    
# Page Configuration
st.set_page_config(layout="wide")

# Dashboard Title & Header
st.markdown("<h1 style='text-align: center; font-size: 48px;'>FinClean Studio 📊</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 20px; color: grey;'>Unified Financial ETL & Interactive Analytics</p>", unsafe_allow_html=True)

tab1, tab2 = st.tabs(["Raw Data", "Chart"])

# Tab 1: Raw Data View
with tab1:
    @st.cache_data
    def load_data():
        query = "SELECT * FROM cleaned_transactions"
        return pd.read_sql(query, engine)

    df = load_data()

    st.subheader("Raw Data")
    st.write(df)

# Key Performance Indicators (KPI) Calculations
expenses_df = df.loc[df['category'] != 'salary']
total_expenses = expenses_df['amount(MYR)'].sum()
highest_category = expenses_df.groupby('category')['amount(MYR)'].sum().idxmax()
highest_value = expenses_df.groupby('category')['amount(MYR)'].sum().max()
avg_per_month = expenses_df.groupby(expenses_df['date'].dt.to_period("M"))['amount(MYR)'].sum().mean()

df["date"] = pd.to_datetime(df["date"], errors="coerce")
monthly_sum = expenses_df.groupby(expenses_df['date'].dt.to_period("M"))['amount(MYR)'].sum()
avg_per_month = monthly_sum.mean()

# Tab 2: Analytics & Visualizations
with tab2: 
    # Summary Metrics Cards
    col1, col2, col3 = st.columns([1,1,1])
    with col1:
        st.metric("Total Expenses in Year", f"RM {total_expenses:,.2f}")

    with col2:
        st.metric("Highest Spend (Category)", f"RM{highest_value:,.2f}", f"{highest_category}")

    with col3:
        st.metric("Average per Month", f"RM{avg_per_month:,.2f}")
        
    # Time-Series Analysis: Monthly Expense Trend
    st.subheader("Monthly Expense Trend (MYR)")
    monthly_sum.index = monthly_sum.index.to_timestamp()
    st.line_chart(monthly_sum)

    # Categorical Breakdown Charts
    col4, col5, col6 = st.columns([1,1,1])

    with col4:
        # Category Breakdown Bar Chart
        st.subheader("Total Expenses by Category")
        chart_data = expenses_df.groupby("category")["amount(MYR)"].sum()
        st.bar_chart(chart_data)

    with col5:
        # Category Share Pie Chart
        pie_chart = px.pie(expenses_df, names='category', values='amount(MYR)', title="Expense Distribution by Category")
        st.plotly_chart(pie_chart, use_container_width=True)
        
    with col6:
        # Account Distribution Bar Chart
        st.subheader("Total Expenses by Account")
        account_sum = expenses_df.groupby('account_id')['amount(MYR)'].sum()
        st.bar_chart(account_sum)