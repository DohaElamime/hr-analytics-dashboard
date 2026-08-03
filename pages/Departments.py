"""
==========================================
HR Analytics Dashboard
Departments Page
Author : Doha Elamime
==========================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================
# Departments Page
# ==========================================

def departments_page(df):

    st.title("🏢 Departments Analysis")

    st.markdown("""
Analyze the performance of each department,
including salaries, employee count,
performance and attrition.
""")

    st.divider()

    # ======================================
    # Department Summary
    # ======================================

    department = (

        df.groupby("Department")

        .agg(

            Employees=("EmployeeID", "count"),

            AverageSalary=("Salary", "mean"),

            AveragePerformance=("PerformanceScore", "mean"),

            AverageAge=("Age", "mean")

        )

        .reset_index()

    )

    department["AverageSalary"] = department["AverageSalary"].round(2)

    department["AveragePerformance"] = department["AveragePerformance"].round(2)

    department["AverageAge"] = department["AverageAge"].round(1)

    # ======================================
    # KPIs
    # ======================================

    st.subheader("📊 Department Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Departments",
        department.shape[0]
    )

    c2.metric(
        "Employees",
        df.shape[0]
    )

    c3.metric(
        "Average Salary",
        f"${department['AverageSalary'].mean():,.0f}"
    )

    c4.metric(
        "Average Performance",
        round(
            department["AveragePerformance"].mean(),
            2
        )
    )

    st.divider()

    # ======================================
    # Department Table
    # ======================================

    st.subheader("📋 Department Summary")

    st.dataframe(

        department,

        width="stretch",

        hide_index=True

    )

    st.divider()

    # ======================================
    # Employees by Department
    # ======================================

    st.subheader("👥 Employees by Department")

    fig = px.bar(

        department,

        x="Department",

        y="Employees",

        color="Employees",

        text="Employees",

        title="Employees per Department"

    )

    fig.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(

        fig,

        width="stretch"

    )

    st.divider()
    # ======================================
    # Average Salary by Department
    # ======================================

    st.subheader("💰 Average Salary by Department")

    fig = px.bar(

        department,

        x="Department",

        y="AverageSalary",

        color="AverageSalary",

        text_auto=".2s",

        title="Average Salary"

    )

    fig.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.divider()

    # ======================================
    # Average Performance
    # ======================================

    st.subheader("⭐ Average Performance")

    fig = px.bar(

        department,

        x="Department",

        y="AveragePerformance",

        color="AveragePerformance",

        text_auto=".2f",

        title="Performance by Department"

    )

    fig.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.divider()

    # ======================================
    # Average Age
    # ======================================

    st.subheader("🎂 Average Employee Age")

    fig = px.bar(

        department,

        x="Department",

        y="AverageAge",

        color="AverageAge",

        text_auto=".1f",

        title="Average Age"

    )

    fig.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.divider()

    # ======================================
    # Attrition by Department
    # ======================================

    st.subheader("📉 Attrition by Department")

    attrition = (

        df[df["Attrition"] == "Yes"]

        .groupby("Department")

        .size()

        .reset_index(name="Employees")

    )

    fig = px.bar(

        attrition,

        x="Department",

        y="Employees",

        color="Employees",

        text="Employees",

        title="Employee Attrition"

    )

    fig.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.divider()

    # ======================================
    # Ranking
    # ======================================

    st.subheader("🏆 Department Ranking")

    ranking = department.sort_values(

        by="AveragePerformance",

        ascending=False

    )

    ranking.insert(

        0,

        "Rank",

        range(1, len(ranking) + 1)

    )

    st.dataframe(

        ranking,

        width="stretch",

        hide_index=True

    )

    st.divider()

    # ======================================
    # Export CSV
    # ======================================

    st.subheader("📥 Export Department Summary")

    csv = department.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(

        "⬇ Download CSV",

        csv,

        "departments_summary.csv",

        "text/csv"

    )

    st.divider()

    # ======================================
    # Footer
    # ======================================

    st.success("✅ Department analysis completed successfully.")

    st.caption("""
HR Analytics Dashboard

Developed with:

• Python

• Pandas

• Plotly

• Streamlit

Author : Doha Elamime
""")