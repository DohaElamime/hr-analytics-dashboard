"""
==========================================
HR Analytics Dashboard
Performance Page
Author : Doha Elamime
==========================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================
# Performance Page
# ==========================================

def performance_page(df):

    st.title("⭐ Employee Performance")

    st.markdown("""
Analyze employee performance across departments,
job roles and individual employees.
""")

    st.divider()

    # ======================================
    # KPIs
    # ======================================

    average_score = round(
        df["PerformanceScore"].mean(),
        2
    )

    highest_score = df["PerformanceScore"].max()

    lowest_score = df["PerformanceScore"].min()

    top_employees = (
        df["PerformanceScore"] == highest_score
    ).sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Average Score",
        average_score
    )

    c2.metric(
        "Highest Score",
        highest_score
    )

    c3.metric(
        "Lowest Score",
        lowest_score
    )

    c4.metric(
        "Top Performers",
        top_employees
    )

    st.divider()

    # ======================================
    # Performance Distribution
    # ======================================

    st.subheader("📊 Performance Distribution")

    fig = px.histogram(

        df,

        x="PerformanceScore",

        nbins=5,

        title="Performance Score Distribution"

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
    # Performance by Department
    # ======================================

    st.subheader("🏢 Performance by Department")

    department = (

        df.groupby("Department")["PerformanceScore"]

        .mean()

        .reset_index()

    )

    department["PerformanceScore"] = department[
        "PerformanceScore"
    ].round(2)

    fig = px.bar(

        department,

        x="Department",

        y="PerformanceScore",

        color="PerformanceScore",

        text_auto=".2f",

        title="Average Performance"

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
    # Performance by Job Role
    # ======================================

    st.subheader("💼 Performance by Job Role")

    jobs = (

        df.groupby("JobRole")["PerformanceScore"]

        .mean()

        .reset_index()

    )

    jobs["PerformanceScore"] = jobs[
        "PerformanceScore"
    ].round(2)

    fig = px.bar(

        jobs,

        x="JobRole",

        y="PerformanceScore",

        color="PerformanceScore",

        text_auto=".2f",

        title="Average Performance by Job Role"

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
    # Top Performers
    # ======================================

    st.subheader("🏆 Top 10 Performers")

    top = (
        df.sort_values(
            by="PerformanceScore",
            ascending=False
        )
        .head(10)
    )

    st.dataframe(

        top[
            [
                "FirstName",
                "LastName",
                "Department",
                "JobRole",
                "PerformanceScore",
                "Salary"
            ]
        ],

        width="stretch",

        hide_index=True

    )

    st.divider()

    # ======================================
    # Lowest Performers
    # ======================================

    st.subheader("📉 Lowest Performance Employees")

    lowest = (
        df.sort_values(
            by="PerformanceScore",
            ascending=True
        )
        .head(10)
    )

    st.dataframe(

        lowest[
            [
                "FirstName",
                "LastName",
                "Department",
                "JobRole",
                "PerformanceScore",
                "Salary"
            ]
        ],

        width="stretch",

        hide_index=True

    )

    st.divider()

    # ======================================
    # Salary vs Performance
    # ======================================

    st.subheader("💰 Salary vs Performance")

    fig = px.scatter(

        df,

        x="Salary",

        y="PerformanceScore",

        color="Department",

        size="Experience",

        hover_data=[
            "FirstName",
            "LastName"
        ],

        title="Salary vs Performance"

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
    # Age vs Performance
    # ======================================

    st.subheader("🎂 Age vs Performance")

    fig = px.scatter(

        df,

        x="Age",

        y="PerformanceScore",

        color="Department",

        hover_data=[
            "FirstName",
            "LastName"
        ],

        title="Age vs Performance"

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
    # Complete Employee Performance Table
    # ======================================

    st.subheader("📋 Employee Performance")

    performance_table = df[
        [
            "FirstName",
            "LastName",
            "Department",
            "JobRole",
            "PerformanceScore",
            "Salary",
            "Experience"
        ]
    ].sort_values(
        by="PerformanceScore",
        ascending=False
    )

    st.dataframe(

        performance_table,

        width="stretch",

        hide_index=True

    )

    st.divider()

    # ======================================
    # Export CSV
    # ======================================

    st.subheader("📥 Export Performance Report")

    csv = performance_table.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(

        "⬇ Download Performance Report",

        csv,

        "performance_report.csv",

        "text/csv"

    )

    st.divider()

    # ======================================
    # Footer
    # ======================================

    st.success("✅ Performance analysis completed successfully.")

    st.caption("""
HR Analytics Dashboard

Developed using:

• Python

• Pandas

• Plotly

• Streamlit

Author : Doha Elamime
""")