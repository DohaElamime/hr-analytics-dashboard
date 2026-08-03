"""
==========================================
HR Analytics Dashboard
Salary Analysis Page
Author : Doha Elamime
==========================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================
# Salary Page
# ==========================================

def salary_page(df):

    st.title("💰 Salary Analysis")

    st.markdown("""
Analyze employee salaries across departments,
job roles and experience levels.
""")

    st.divider()

    # ======================================
    # KPIs
    # ======================================

    avg_salary = round(df["Salary"].mean(), 2)

    max_salary = df["Salary"].max()

    min_salary = df["Salary"].min()

    total_salary = df["Salary"].sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Average Salary",
        f"${avg_salary:,.0f}"
    )

    c2.metric(
        "Highest Salary",
        f"${max_salary:,.0f}"
    )

    c3.metric(
        "Lowest Salary",
        f"${min_salary:,.0f}"
    )

    c4.metric(
        "Payroll",
        f"${total_salary:,.0f}"
    )

    st.divider()

    # ======================================
    # Salary Distribution
    # ======================================

    st.subheader("📊 Salary Distribution")

    fig = px.histogram(
        df,
        x="Salary",
        nbins=30,
        title="Salary Distribution"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.divider()

    # ======================================
    # Salary by Department
    # ======================================

    st.subheader("🏢 Average Salary by Department")

    department = (
        df.groupby("Department")["Salary"]
        .mean()
        .reset_index()
    )

    department["Salary"] = department["Salary"].round(2)

    fig = px.bar(
        department,
        x="Department",
        y="Salary",
        color="Salary",
        text_auto=".2s",
        title="Average Salary by Department"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.divider()

    # ======================================
    # Salary by Job Role
    # ======================================

    st.subheader("💼 Average Salary by Job Role")

    jobs = (
        df.groupby("JobRole")["Salary"]
        .mean()
        .reset_index()
    )

    jobs["Salary"] = jobs["Salary"].round(2)

    fig = px.bar(
        jobs,
        x="JobRole",
        y="Salary",
        color="Salary",
        text_auto=".2s",
        title="Average Salary by Job Role"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.divider()
    # ======================================
    # Salary Boxplot
    # ======================================

    st.subheader("📦 Salary Distribution by Department")

    fig = px.box(

        df,

        x="Department",

        y="Salary",

        color="Department",

        title="Salary Distribution by Department"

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
    # Salary vs Experience
    # ======================================

    st.subheader("📈 Salary vs Experience")

    fig = px.scatter(

        df,

        x="Experience",

        y="Salary",

        color="Department",

        size="PerformanceScore",

        hover_data=[
            "FirstName",
            "LastName"
        ],

        title="Salary vs Experience"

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
    # Salary vs Performance
    # ======================================

    st.subheader("⭐ Salary vs Performance")

    fig = px.scatter(

        df,

        x="PerformanceScore",

        y="Salary",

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
    # Top 10 Highest Salaries
    # ======================================

    st.subheader("👑 Top 10 Highest Salaries")

    top_salary = (

        df.sort_values(

            by="Salary",

            ascending=False

        )

        .head(10)

    )

    st.dataframe(

        top_salary[
            [
                "EmployeeID",
                "FirstName",
                "LastName",
                "Department",
                "JobRole",
                "Salary"
            ]
        ],

        width="stretch",

        hide_index=True

    )

    st.divider()

    # ======================================
    # Salary Table
    # ======================================

    st.subheader("📋 Employee Salary Table")

    salary_table = df[
        [
            "EmployeeID",
            "FirstName",
            "LastName",
            "Department",
            "JobRole",
            "Salary",
            "Experience",
            "PerformanceScore"
        ]
    ].sort_values(
        by="Salary",
        ascending=False
    )

    st.dataframe(

        salary_table,

        width="stretch",

        hide_index=True

    )

    st.divider()

    # ======================================
    # Salary Statistics
    # ======================================

    st.subheader("📊 Salary Statistics")

    stats = pd.DataFrame({

        "Metric": [

            "Minimum Salary",

            "Maximum Salary",

            "Average Salary",

            "Median Salary",

            "Standard Deviation",

            "Total Payroll"

        ],

        "Value": [

            df["Salary"].min(),

            df["Salary"].max(),

            round(df["Salary"].mean(), 2),

            round(df["Salary"].median(), 2),

            round(df["Salary"].std(), 2),

            round(df["Salary"].sum(), 2)

        ]

    })

    st.dataframe(

        stats,

        width="stretch",

        hide_index=True

    )

    st.divider()

    # ======================================
    # Export CSV
    # ======================================

    st.subheader("📥 Export Salary Report")

    csv = salary_table.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(

        label="⬇ Download Salary Report",

        data=csv,

        file_name="salary_report.csv",

        mime="text/csv"

    )

    st.divider()

    # ======================================
    # Footer
    # ======================================

    st.success("✅ Salary analysis completed successfully.")

    st.caption("""
HR Analytics Dashboard

Developed with:

• Python

• Pandas

• Plotly

• Streamlit

Author : Doha Elamime
""")