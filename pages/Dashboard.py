"""
==========================================
HR Analytics Dashboard
Dashboard Page
Author : Doha Elamime
==========================================
"""

import streamlit as st

from utils.kpi import display_kpis

from utils.recommendation import business_insights

from utils.plots import (
    employees_department_chart,
    gender_chart,
    salary_distribution,
    age_distribution,
    performance_chart,
    education_chart,
    attrition_chart,
    jobrole_chart,
    city_chart,
    hiring_trend_chart,
    salary_department_chart,
    salary_boxplot,
    correlation_chart,
    department_treemap,
    salary_performance_chart,
    overtime_attrition_chart
)


# ==========================================
# Dashboard
# ==========================================

def dashboard_page(df):

    # ======================================
    # Title
    # ======================================

    st.title("👨‍💼 HR Analytics Dashboard")

    st.markdown("""
Welcome to the **HR Analytics Dashboard**.

Analyze employee performance, salaries, departments,
attrition and workforce insights through interactive
visualizations.
""")

    st.divider()

    # ======================================
    # KPI Cards
    # ======================================

    st.subheader("📌 Human Resources KPIs")

    display_kpis(df)

    st.divider()

    # ======================================
    # Business Insights
    # ======================================

    st.subheader("🧠 Business Insights")

    insights = business_insights(df)

    for insight in insights:

        st.success(insight)

    st.divider()

    # ======================================
    # Employees
    # ======================================

    st.subheader("👥 Workforce Overview")

    col1, col2 = st.columns(2)

    with col1:

        employees_department_chart(df)

    with col2:

        gender_chart(df)

    st.divider()

    # ======================================
    # Salary
    # ======================================

    st.subheader("💰 Salary Analysis")

    col1, col2 = st.columns(2)

    with col1:

        salary_distribution(df)

    with col2:

        salary_department_chart(df)

    st.divider()

    # ======================================
    # Employees Information
    # ======================================

    st.info("""
The charts above provide an overview of the workforce,
salary distribution and department structure.
""")

    st.divider()
    # ======================================
    # Age & Performance
    # ======================================

    st.subheader("🎂 Employee Profile")

    col1, col2 = st.columns(2)

    with col1:

        age_distribution(df)

    with col2:

        performance_chart(df)

    st.divider()

    # ======================================
    # Education & Job Roles
    # ======================================

    st.subheader("🎓 Education & Job Roles")

    col1, col2 = st.columns(2)

    with col1:

        education_chart(df)

    with col2:

        jobrole_chart(df)

    st.divider()

    # ======================================
    # Attrition & Overtime
    # ======================================

    st.subheader("📉 Employee Attrition")

    col1, col2 = st.columns(2)

    with col1:

        attrition_chart(df)

    with col2:

        overtime_attrition_chart(df)

    st.divider()

    st.info("""
These charts help identify employee turnover trends
and the potential impact of overtime on retention.
""")

    st.divider()

    # ======================================
    # Cities & Hiring Trend
    # ======================================

    st.subheader("🌍 Workforce Location")

    col1, col2 = st.columns(2)

    with col1:

        city_chart(df)

    with col2:

        hiring_trend_chart(df)

    st.divider()

    # ======================================
    # Salary Analysis
    # ======================================

    st.subheader("💵 Advanced Salary Analysis")

    salary_boxplot(df)

    st.divider()

    # ======================================
    # Correlation Matrix
    # ======================================

    st.subheader("🔥 Correlation Matrix")

    correlation_chart(df)

    st.divider()

    # ======================================
    # Treemap
    # ======================================

    st.subheader("🌳 Department Structure")

    department_treemap(df)

    st.divider()

    # ======================================
    # Salary vs Performance
    # ======================================

    st.subheader("📈 Salary vs Performance")

    salary_performance_chart(df)

    st.divider()

    # ======================================
    # Dashboard Summary
    # ======================================

    st.success("✅ HR Dashboard loaded successfully.")

    st.caption("""
HR Analytics Dashboard

Developed using:

• Python

• Pandas

• Plotly

• Streamlit

• SQLite

Author : Doha Elamime
""")