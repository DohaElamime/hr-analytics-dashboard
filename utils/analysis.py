"""
==========================================
HR Analytics Dashboard
Analysis Module
Author : Doha Elamime
==========================================
"""


def summary(df):

    return {

        "Employees": len(df),

        "Departments": df["Department"].nunique(),

        "Average Salary": round(df["Salary"].mean(), 2),

        "Average Age": round(df["Age"].mean(), 1),

        "Average Performance": round(
            df["PerformanceScore"].mean(),
            2
        ),

        "Average Experience": round(
            df["Experience"].mean(),
            2
        ),

        "Attrition Rate": round(

            (df["Attrition"] == "Yes").mean() * 100,

            2

        )

    }