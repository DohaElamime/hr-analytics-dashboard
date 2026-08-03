"""
==========================================
HR Analytics Dashboard
Visualization Module
Author : Doha Elamime
==========================================
"""

import streamlit as st
import plotly.express as px


# ==========================================
# Employees by Department
# ==========================================

def employees_department_chart(df):

    department = (
        df["Department"]
        .value_counts()
        .reset_index()
    )

    department.columns = ["Department", "Employees"]

    fig = px.bar(
        department,
        x="Department",
        y="Employees",
        color="Department",
        text="Employees",
        title="Employees by Department"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Gender Distribution
# ==========================================

def gender_chart(df):

    gender = (
        df["Gender"]
        .value_counts()
        .reset_index()
    )

    gender.columns = ["Gender", "Employees"]

    fig = px.pie(
        gender,
        names="Gender",
        values="Employees",
        hole=0.45,
        title="Gender Distribution"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Salary Distribution
# ==========================================

def salary_distribution(df):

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


# ==========================================
# Age Distribution
# ==========================================

def age_distribution(df):

    fig = px.histogram(
        df,
        x="Age",
        nbins=25,
        title="Age Distribution"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Performance Distribution
# ==========================================

def performance_chart(df):

    performance = (
        df["PerformanceScore"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    performance.columns = [
        "Performance",
        "Employees"
    ]

    fig = px.bar(
        performance,
        x="Performance",
        y="Employees",
        color="Employees",
        title="Performance Score"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Education Level
# ==========================================

def education_chart(df):

    education = (
        df["Education"]
        .value_counts()
        .reset_index()
    )

    education.columns = [
        "Education",
        "Employees"
    ]

    fig = px.bar(
        education,
        x="Education",
        y="Employees",
        color="Education",
        title="Education Level"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )
# ==========================================
# Attrition Chart
# ==========================================

def attrition_chart(df):

    attrition = (
        df["Attrition"]
        .value_counts()
        .reset_index()
    )

    attrition.columns = [
        "Attrition",
        "Employees"
    ]

    fig = px.pie(
        attrition,
        names="Attrition",
        values="Employees",
        hole=0.45,
        title="Employee Attrition"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Job Roles
# ==========================================

def jobrole_chart(df):

    jobs = (
        df["JobRole"]
        .value_counts()
        .reset_index()
    )

    jobs.columns = [
        "Job Role",
        "Employees"
    ]

    fig = px.bar(
        jobs,
        x="Job Role",
        y="Employees",
        color="Employees",
        title="Employees by Job Role"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Cities
# ==========================================

def city_chart(df):

    cities = (
        df["City"]
        .value_counts()
        .reset_index()
    )

    cities.columns = [
        "City",
        "Employees"
    ]

    fig = px.bar(
        cities,
        x="City",
        y="Employees",
        color="City",
        title="Employees by City"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Hiring Trend
# ==========================================

def hiring_trend_chart(df):

    if "HireYear" not in df.columns:
        return

    hiring = (
        df.groupby("HireYear")
        .size()
        .reset_index(name="Employees")
    )

    fig = px.line(
        hiring,
        x="HireYear",
        y="Employees",
        markers=True,
        title="Hiring Trend"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Salary by Department
# ==========================================

def salary_department_chart(df):

    salary = (
        df.groupby("Department")["Salary"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        salary,
        x="Department",
        y="Salary",
        color="Salary",
        title="Average Salary by Department"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Salary Boxplot
# ==========================================

def salary_boxplot(df):

    fig = px.box(
        df,
        x="Department",
        y="Salary",
        color="Department",
        title="Salary Distribution by Department"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Correlation Matrix
# ==========================================

def correlation_chart(df):

    corr = (
        df.select_dtypes(include="number")
        .corr()
        .round(2)
    )

    fig = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        title="Correlation Matrix"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Treemap
# ==========================================

def department_treemap(df):

    fig = px.treemap(
        df,
        path=["Department", "JobRole"],
        values="Salary",
        color="PerformanceScore",
        title="Department Treemap"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Scatter Plot
# ==========================================

def salary_performance_chart(df):

    fig = px.scatter(
        df,
        x="Salary",
        y="PerformanceScore",
        color="Department",
        size="Experience",
        hover_data=["FirstName", "LastName"],
        title="Salary vs Performance"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )


# ==========================================
# Overtime vs Attrition
# ==========================================

def overtime_attrition_chart(df):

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
        title="Overtime vs Attrition"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(
        fig,
        width="stretch"
    )