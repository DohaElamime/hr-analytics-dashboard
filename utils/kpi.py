"""
==========================================
HR Analytics Dashboard
KPI Module
Author : Doha Elamime
==========================================
"""

import streamlit as st

from utils.analysis import summary


def display_kpis(df):

    stats = summary(df)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Employees",
        stats["Employees"]
    )

    c2.metric(
        "Departments",
        stats["Departments"]
    )

    c3.metric(
        "Average Salary",
        f"${stats['Average Salary']:,.0f}"
    )

    c4.metric(
        "Attrition",
        f"{stats['Attrition Rate']}%"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Average Age",
        stats["Average Age"]
    )

    c2.metric(
        "Performance",
        stats["Average Performance"]
    )

    c3.metric(
        "Experience",
        stats["Average Experience"]
    )