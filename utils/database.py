"""
==========================================
HR Analytics Dashboard
SQLite Database Module
Author : Doha Elamime
==========================================
"""

import sqlite3
import pandas as pd

from config import DATABASE_PATH


# ==========================================
# Connection
# ==========================================

def get_connection():
    """
    Create SQLite connection.
    """

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


# ==========================================
# Save DataFrame
# ==========================================

def save_dataframe(df):
    """
    Save DataFrame into SQLite.
    """

    conn = get_connection()

    df.to_sql(
        "employees",
        conn,
        if_exists="replace",
        index=False
    )

    conn.commit()

    conn.close()


# ==========================================
# Load Data
# ==========================================

def load_dataframe():
    """
    Load DataFrame from SQLite.
    """

    conn = get_connection()

    df = pd.read_sql(
        "SELECT * FROM employees",
        conn
    )

    conn.close()

    return df


# ==========================================
# Total Employees
# ==========================================

def total_employees():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM employees"
    )

    result = cursor.fetchone()[0]

    conn.close()

    return result


# ==========================================
# Average Salary
# ==========================================

def average_salary():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT AVG(Salary) FROM employees"
    )

    result = cursor.fetchone()[0]

    conn.close()

    return round(result, 2)


# ==========================================
# Employees by Department
# ==========================================

def employees_by_department():

    conn = get_connection()

    query = """
        SELECT
            Department,
            COUNT(*) AS Employees
        FROM employees
        GROUP BY Department
        ORDER BY Employees DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


# ==========================================
# Salary by Department
# ==========================================

def salary_by_department():

    conn = get_connection()

    query = """
        SELECT
            Department,
            ROUND(AVG(Salary),2) AS AverageSalary
        FROM employees
        GROUP BY Department
        ORDER BY AverageSalary DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


# ==========================================
# Attrition Summary
# ==========================================

def attrition_summary():

    conn = get_connection()

    query = """
        SELECT
            Attrition,
            COUNT(*) AS Employees
        FROM employees
        GROUP BY Attrition
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


# ==========================================
# Close Database
# ==========================================

def close_connection(connection):
    """
    Close SQLite connection.
    """

    if connection:

        connection.close()