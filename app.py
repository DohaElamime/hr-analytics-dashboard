"""
==========================================
HR Analytics Dashboard
Main Application
Author : Doha Elamime
==========================================
"""

# ==========================================
# Imports
# ==========================================

import streamlit as st

from config import *

from utils.loader import load_csv
from utils.cleaner import clean_dataset
from utils.database import save_dataframe

from pages.Dashboard import dashboard_page
from pages.Employees import employees_page
from pages.Departments import departments_page
from pages.Performance import performance_page
from pages.Attrition import attrition_page
from pages.Salary import salary_page
from pages.Reports import reports_page


# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(

    page_title=PAGE_TITLE,

    page_icon=APP_ICON,

    layout=LAYOUT,

    initial_sidebar_state=SIDEBAR_STATE

)


# ==========================================
# Load CSS
# ==========================================

def load_css():

    try:

        with open("styles/style.css") as css:

            st.markdown(

                f"<style>{css.read()}</style>",

                unsafe_allow_html=True

            )

    except FileNotFoundError:

        pass


load_css()


# ==========================================
# Sidebar
# ==========================================

st.sidebar.image(

    LOGO,

    width=180

)

st.sidebar.title(APP_NAME)

st.sidebar.markdown("---")

uploaded_file = st.sidebar.file_uploader(

    "📂 Upload HR Dataset",

    type=["csv"]

)

st.sidebar.markdown("---")

page = st.sidebar.radio(

    "📑 Navigation",

    [

        "🏠 Dashboard",

        "👥 Employees",

        "🏢 Departments",

        "⭐ Performance",

        "📉 Attrition",

        "💰 Salary",

        "📄 Reports"

    ]

)

st.sidebar.markdown("---")

st.sidebar.info(

    """
HR Analytics Dashboard

Developed by

Doha Elamime
"""
)


# ==========================================
# Load Dataset
# ==========================================

if uploaded_file is not None:

    df = load_csv(uploaded_file)

else:

    df = load_csv(DEFAULT_DATASET)

if df is None:

    st.error("Unable to load dataset.")

    st.stop()


# ==========================================
# Clean Dataset
# ==========================================

df, report = clean_dataset(df)


# ==========================================
# Save SQLite
# ==========================================

save_dataframe(df)


# ==========================================
# Navigation
# ==========================================

if page == "🏠 Dashboard":

    dashboard_page(df)

elif page == "👥 Employees":

    employees_page(df)

elif page == "🏢 Departments":

    departments_page(df)

elif page == "⭐ Performance":

    performance_page(df)

elif page == "📉 Attrition":

    attrition_page(df)

elif page == "💰 Salary":

    salary_page(df)

elif page == "📄 Reports":

    reports_page(df)