"""
==========================================
HR Analytics Dashboard
Data Cleaning Module
Author : Doha Elamime
==========================================
"""

import pandas as pd


# ==========================================
# Clean Dataset
# ==========================================

def clean_dataset(df):

    report = {}

    df = df.copy()

    # Remove duplicates
    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()

    report["Duplicates Removed"] = int(duplicates)

    # Missing values
    numeric_columns = df.select_dtypes(include="number").columns

    for col in numeric_columns:
        df[col] = df[col].fillna(df[col].median())

    object_columns = df.select_dtypes(include="object").columns

    for col in object_columns:
        df[col] = df[col].fillna("Unknown")

    # Hire Date
    if "HireDate" in df.columns:

        hire = pd.to_datetime(
            df["HireDate"],
            errors="coerce"
        )

        df["HireDate"] = hire.dt.strftime("%Y-%m-%d")

        df["HireYear"] = hire.dt.year

    report["Rows"] = len(df)

    report["Columns"] = len(df.columns)

    report["Missing Values"] = int(df.isnull().sum().sum())

    return df, report