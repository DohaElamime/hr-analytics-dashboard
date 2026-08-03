"""
==========================================
HR Analytics Dashboard
Employees Page
Author : Doha Elamime
==========================================
"""

import streamlit as st
import pandas as pd


# ==========================================
# Employees Page
# ==========================================

def employees_page(df):

    st.title("👥 Employees")

    st.markdown("""
Browse, search and filter employees.
""")

    st.divider()

    # ======================================
    # Filters
    # ======================================

    st.subheader("🔍 Filters")

    col1, col2 = st.columns(2)

    with col1:

        department = st.selectbox(

            "Department",

            ["All"] + sorted(df["Department"].unique().tolist())

        )

    with col2:

        gender = st.selectbox(

            "Gender",

            ["All"] + sorted(df["Gender"].unique().tolist())

        )

    col1, col2 = st.columns(2)

    with col1:

        city = st.selectbox(

            "City",

            ["All"] + sorted(df["City"].unique().tolist())

        )

    with col2:

        job = st.selectbox(

            "Job Role",

            ["All"] + sorted(df["JobRole"].unique().tolist())

        )

    # ======================================
    # Search
    # ======================================

    search = st.text_input(

        "🔎 Search Employee"

    )

    # ======================================
    # Filtering
    # ======================================

    filtered = df.copy()

    if department != "All":

        filtered = filtered[
            filtered["Department"] == department
        ]

    if gender != "All":

        filtered = filtered[
            filtered["Gender"] == gender
        ]

    if city != "All":

        filtered = filtered[
            filtered["City"] == city
        ]

    if job != "All":

        filtered = filtered[
            filtered["JobRole"] == job
        ]

    if search:

        filtered = filtered[
            filtered["FirstName"]
            .str.contains(search, case=False)

            |

            filtered["LastName"]
            .str.contains(search, case=False)
        ]

    st.divider()

    # ======================================
    # Statistics
    # ======================================

    st.subheader("📊 Statistics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Employees",
        len(filtered)
    )

    c2.metric(
        "Average Salary",
        f"${filtered['Salary'].mean():,.0f}"
    )

    c3.metric(
        "Average Age",
        round(filtered["Age"].mean(), 1)
    )

    c4.metric(
        "Performance",
        round(filtered["PerformanceScore"].mean(), 2)
    )

    st.divider()
    # ======================================
    # Employee Table
    # ======================================

    st.subheader("📋 Employee List")

    st.dataframe(
        filtered,
        width="stretch",
        hide_index=True
    )

    st.divider()

    # ======================================
    # Top 10 Highest Salaries
    # ======================================

    st.subheader("💰 Top 10 Highest Paid Employees")

    highest_salary = (
        filtered.sort_values(
            by="Salary",
            ascending=False
        )
        .head(10)
    )

    st.dataframe(
        highest_salary[
            [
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
    # Top Performers
    # ======================================

    st.subheader("⭐ Top Performers")

    top_performance = (
        filtered.sort_values(
            by="PerformanceScore",
            ascending=False
        )
        .head(10)
    )

    st.dataframe(
        top_performance[
            [
                "FirstName",
                "LastName",
                "Department",
                "JobRole",
                "PerformanceScore"
            ]
        ],
        width="stretch",
        hide_index=True
    )

    st.divider()

    # ======================================
    # Export CSV
    # ======================================

    st.subheader("📥 Export Employees")

    csv = (
        filtered
        .to_csv(index=False)
        .encode("utf-8")
    )

    st.download_button(

        label="⬇ Download CSV",

        data=csv,

        file_name="employees.csv",

        mime="text/csv"

    )

    st.divider()

    # ======================================
    # Footer
    # ======================================

    st.success("✅ Employees page loaded successfully.")

    st.caption("""
HR Analytics Dashboard

Developed with:

• Python

• Pandas

• Plotly

• Streamlit

Author : Doha Elamime
""")