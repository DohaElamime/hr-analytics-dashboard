"""
==========================================
HR Analytics Dashboard
Data Loader Module
Author : Doha Elamime
==========================================
"""

import pandas as pd
import streamlit as st


# ==========================================
# Load CSV
# ==========================================

def load_csv(file):
    """
    Load CSV dataset.
    """

    try:

        df = pd.read_csv(file)

        # Clean column names
        df.columns = df.columns.str.strip()

        return df

    except Exception as e:

        st.error(f"Error loading dataset: {e}")

        return None