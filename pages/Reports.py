"""
==========================================
HR Analytics Dashboard
Reports Page
Author : Doha Elamime
==========================================
"""

import streamlit as st
import pandas as pd

from utils.analysis import summary
from utils.recommendation import business_insights
from utils.exporter import (
    export_csv,
    export_excel,
    export_pdf
)


# ==========================================
# Reports Page
# ==========================================

def reports_page(df):

    st.title("📄 HR Reports Center")

    st.markdown("""
Generate and export professional Human Resources reports.
""")

    st.divider()

    # ======================================
    # Executive Summary
    # ======================================

    st.header("📊 Executive Summary")

    stats = summary(df)

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "Employees",
            stats["Employees"]
        )

    with c2:

        st.metric(
            "Departments",
            stats["Departments"]
        )

    with c3:

        st.metric(
            "Average Salary",
            f"${stats['Average Salary']:,.0f}"
        )

    with c4:

        st.metric(
            "Attrition Rate",
            f"{stats['Attrition Rate']}%"
        )

    st.divider()

    # ======================================
    # Additional KPIs
    # ======================================

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Average Age",
            stats["Average Age"]
        )

    with c2:

        st.metric(
            "Performance",
            stats["Average Performance"]
        )

    with c3:

        st.metric(
            "Experience",
            stats["Average Experience"]
        )

    st.divider()

    # ======================================
    # Business Insights
    # ======================================

    st.header("🧠 Business Insights")

    insights = business_insights(df)

    for insight in insights:

        st.success(insight)

    st.divider()

    # ======================================
    # Dataset Preview
    # ======================================

    st.header("📋 Dataset Preview")

    rows = st.slider(

        "Rows to display",

        min_value=5,

        max_value=100,

        value=10

    )

    st.dataframe(

        df.head(rows),

        width="stretch",

        hide_index=True

    )

    st.divider()
    # ======================================
    # Export Reports
    # ======================================

    st.header("📥 Export Reports")

    col1, col2, col3 = st.columns(3)

    # CSV
    with col1:

        csv = export_csv(df)

        st.download_button(

            label="⬇ Download CSV",

            data=csv,

            file_name="hr_dataset.csv",

            mime="text/csv"

        )

    # Excel
    with col2:

        excel = export_excel(df)

        st.download_button(

            label="⬇ Download Excel",

            data=excel,

            file_name="hr_dataset.xlsx",

            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

        )

    # PDF
    with col3:

        pdf = export_pdf(df)

        st.download_button(

            label="⬇ Download PDF",

            data=pdf,

            file_name="hr_report.pdf",

            mime="application/pdf"

        )

    st.divider()

    # ======================================
    # Dataset Information
    # ======================================

    st.header("📊 Dataset Information")

    info = pd.DataFrame({

        "Column": df.columns,

        "Data Type": df.dtypes.astype(str),

        "Missing Values": df.isnull().sum().values,

        "Unique Values": df.nunique().values

    })

    st.dataframe(

        info,

        width="stretch",

        hide_index=True

    )

    st.divider()

    # ======================================
    # Summary Statistics
    # ======================================

    st.header("📈 Summary Statistics")

    st.dataframe(

        df.describe(include="all"),

        width="stretch"

    )

    st.divider()

    # ======================================
    # HR Report
    # ======================================

    st.header("📑 HR Executive Report")

    st.info(f"""
### Workforce Overview

👥 Total Employees : **{stats['Employees']}**

🏢 Departments : **{stats['Departments']}**

💰 Average Salary : **${stats['Average Salary']:,.2f}**

🎂 Average Age : **{stats['Average Age']} years**

⭐ Average Performance : **{stats['Average Performance']} / 5**

📚 Average Experience : **{stats['Average Experience']} years**

📉 Attrition Rate : **{stats['Attrition Rate']}%**
""")

    st.divider()

    # ======================================
    # Footer
    # ======================================

    st.success("✅ HR report generated successfully.")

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