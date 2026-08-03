"""
==========================================
HR Analytics Dashboard
Attrition Page
Author : Doha Elamime
==========================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================
# Attrition Page
# ==========================================

def attrition_page(df):

    st.title("📉 Employee Attrition Analysis")

    st.markdown("""
Analyze employee turnover across departments,
gender, age and overtime.
""")

    st.divider()

    # ======================================
    # KPIs
    # ======================================

    total = len(df)

    left = (df["Attrition"] == "Yes").sum()

    stayed = (df["Attrition"] == "No").sum()

    rate = round((left / total) * 100, 2)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Employees",
        total
    )

    c2.metric(
        "Left Company",
        left
    )

    c3.metric(
        "Still Working",
        stayed
    )

    c4.metric(
        "Attrition Rate",
        f"{rate}%"
    )

    st.divider()

    # ======================================
    # Attrition Overview
    # ======================================

    st.subheader("📊 Attrition Overview")

    overview = (
        df["Attrition"]
        .value_counts()
        .reset_index()
    )

    overview.columns = [
        "Attrition",
        "Employees"
    ]

    fig = px.pie(

        overview,

        names="Attrition",

        values="Employees",

        hole=0.45,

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
    # Attrition by Department
    # ======================================

    st.subheader("🏢 Attrition by Department")

    department = (

        df[df["Attrition"] == "Yes"]

        .groupby("Department")

        .size()

        .reset_index(name="Employees")

    )

    fig = px.bar(

        department,

        x="Department",

        y="Employees",

        color="Employees",

        text="Employees",

        title="Attrition by Department"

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
    # Attrition by Gender
    # ======================================

    st.subheader("👨👩 Attrition by Gender")

    gender = (

        df[df["Attrition"] == "Yes"]

        .groupby("Gender")

        .size()

        .reset_index(name="Employees")

    )

    fig = px.bar(

        gender,

        x="Gender",

        y="Employees",

        color="Gender",

        text="Employees",

        title="Attrition by Gender"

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
    # Attrition by Age
    # ======================================

    st.subheader("🎂 Attrition by Age")

    attrition_age = df[df["Attrition"] == "Yes"].copy()

    fig = px.histogram(
        attrition_age,
        x="Age",
        nbins=20,
        title="Age Distribution of Employees Who Left"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Age",
        yaxis_title="Employees"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.divider()

    # ======================================
    # Overtime vs Attrition
    # ======================================

    st.subheader("⏰ Overtime vs Attrition")

    overtime = (
        df.groupby(["Overtime", "Attrition"])
        .size()
        .reset_index(name="Employees")
    )

    fig = px.bar(
        overtime,
        x="Overtime",
        y="Employees",
        color="Attrition",
        barmode="group",
        text="Employees",
        title="Overtime vs Employee Attrition"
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
    # Salary vs Attrition
    # ======================================

    st.subheader("💰 Salary vs Attrition")

    fig = px.box(
        df,
        x="Attrition",
        y="Salary",
        color="Attrition",
        title="Salary Distribution by Attrition"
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
    # Performance vs Attrition
    # ======================================

    st.subheader("⭐ Performance vs Attrition")

    performance = (
        df.groupby(
            ["PerformanceScore", "Attrition"]
        )
        .size()
        .reset_index(name="Employees")
    )

    fig = px.bar(
        performance,
        x="PerformanceScore",
        y="Employees",
        color="Attrition",
        barmode="group",
        title="Performance Score vs Attrition"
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
    # Experience vs Attrition
    # ======================================

    st.subheader("📚 Experience vs Attrition")

    fig = px.box(
        df,
        x="Attrition",
        y="Experience",
        color="Attrition",
        title="Professional Experience vs Attrition"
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
    # Years at Company vs Attrition
    # ======================================

    st.subheader("🏢 Years at Company vs Attrition")

    fig = px.box(
        df,
        x="Attrition",
        y="YearsAtCompany",
        color="Attrition",
        title="Years at Company vs Attrition"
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
    # Attrition by Job Role
    # ======================================

    st.subheader("💼 Attrition by Job Role")

    job_attrition = (
        df[df["Attrition"] == "Yes"]
        .groupby("JobRole")
        .size()
        .reset_index(name="Employees")
        .sort_values(
            by="Employees",
            ascending=False
        )
    )

    fig = px.bar(
        job_attrition,
        x="JobRole",
        y="Employees",
        color="Employees",
        text="Employees",
        title="Attrition by Job Role"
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
    # Employees Who Left
    # ======================================

    st.subheader("📋 Employees Who Left")

    employees_left = df[
        df["Attrition"] == "Yes"
    ].copy()

    columns_to_display = [
        "EmployeeID",
        "FirstName",
        "LastName",
        "Gender",
        "Age",
        "Department",
        "JobRole",
        "Salary",
        "PerformanceScore",
        "Experience",
        "YearsAtCompany",
        "Overtime"
    ]

    columns_to_display = [
        column
        for column in columns_to_display
        if column in employees_left.columns
    ]

    st.dataframe(
        employees_left[columns_to_display],
        width="stretch",
        hide_index=True
    )

    st.divider()

    # ======================================
    # Attrition Insights
    # ======================================

    st.subheader("🧠 Attrition Insights")

    if left > 0:

        department_rates = (
            df.assign(
                Left=df["Attrition"]
                .astype(str)
                .str.strip()
                .str.lower()
                .eq("yes")
            )
            .groupby("Department")["Left"]
            .mean()
            .mul(100)
        )

        highest_attrition_department = (
            department_rates.idxmax()
        )

        highest_attrition_rate = (
            department_rates.max()
        )

        overtime_rate = (
            df.loc[
                df["Overtime"] == "Yes",
                "Attrition"
            ]
            .astype(str)
            .str.strip()
            .str.lower()
            .eq("yes")
            .mean()
            * 100
        )

        no_overtime_rate = (
            df.loc[
                df["Overtime"] == "No",
                "Attrition"
            ]
            .astype(str)
            .str.strip()
            .str.lower()
            .eq("yes")
            .mean()
            * 100
        )

        st.info(
            f"""
📉 Overall attrition rate: **{rate:.2f}%**

🏢 Department with the highest attrition rate:
**{highest_attrition_department} ({highest_attrition_rate:.2f}%)**

⏰ Attrition rate among employees working overtime:
**{overtime_rate:.2f}%**

🕒 Attrition rate among employees without overtime:
**{no_overtime_rate:.2f}%**
"""
        )

    else:

        st.success(
            "No employee attrition was detected in the dataset."
        )

    st.divider()

    # ======================================
    # Export
    # ======================================

    st.subheader("📥 Export Attrition Report")

    csv = (
        employees_left
        .to_csv(index=False)
        .encode("utf-8")
    )

    st.download_button(
        label="⬇ Download Attrition Report",
        data=csv,
        file_name="attrition_report.csv",
        mime="text/csv"
    )

    st.divider()

    # ======================================
    # Footer
    # ======================================

    st.success(
        "✅ Attrition analysis completed successfully."
    )

    st.caption("""
HR Analytics Dashboard

Developed using:

• Python
• Pandas
• Plotly
• Streamlit

Author : Doha Elamime
""")