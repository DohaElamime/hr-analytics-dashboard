"""
==========================================
HR Analytics Dashboard
Business Recommendation Module
Author : Doha Elamime
==========================================
"""


def business_insights(df):
    """
    Generate HR business insights.
    """

    insights = []

    # ======================================
    # Total Employees
    # ======================================

    insights.append(
        f"👥 The company currently employs {len(df)} employees."
    )

    # ======================================
    # Average Salary
    # ======================================

    average_salary = df["Salary"].mean()

    insights.append(
        f"💰 The average employee salary is ${average_salary:,.0f}."
    )

    # ======================================
    # Highest Salary Department
    # ======================================

    salary_department = (
        df.groupby("Department")["Salary"]
        .mean()
        .idxmax()
    )

    highest_salary = (
        df.groupby("Department")["Salary"]
        .mean()
        .max()
    )

    insights.append(
        f"🏢 {salary_department} has the highest average salary (${highest_salary:,.0f})."
    )

    # ======================================
    # Best Performance Department
    # ======================================

    best_department = (
        df.groupby("Department")["PerformanceScore"]
        .mean()
        .idxmax()
    )

    best_score = (
        df.groupby("Department")["PerformanceScore"]
        .mean()
        .max()
    )

    insights.append(
        f"⭐ {best_department} has the best average performance ({best_score:.2f}/5)."
    )

    # ======================================
    # Attrition Rate
    # ======================================

    attrition_rate = (
        (df["Attrition"] == "Yes").mean() * 100
    )

    insights.append(
        f"📉 Current employee attrition rate is {attrition_rate:.1f}%."
    )

    # ======================================
    # Department with Highest Attrition
    # ======================================

    attrition = (
        df[df["Attrition"] == "Yes"]
        .groupby("Department")
        .size()
    )

    if not attrition.empty:

        department = attrition.idxmax()

        insights.append(
            f"⚠️ {department} records the highest employee attrition."
        )

    # ======================================
    # Average Experience
    # ======================================

    experience = df["Experience"].mean()

    insights.append(
        f"📚 Employees have an average of {experience:.1f} years of professional experience."
    )

    # ======================================
    # Gender Distribution
    # ======================================

    male = (df["Gender"] == "Male").sum()

    female = (df["Gender"] == "Female").sum()

    insights.append(
        f"👨 {male} male employees and 👩 {female} female employees are currently employed."
    )

    # ======================================
    # Overtime
    # ======================================

    overtime = (
        (df["Overtime"] == "Yes").mean() * 100
    )

    insights.append(
        f"⏰ {overtime:.1f}% of employees regularly work overtime."
    )

    # ======================================
    # Highest Education
    # ======================================

    education = (
        df["Education"]
        .value_counts()
        .idxmax()
    )

    insights.append(
        f"🎓 The most common education level is {education}."
    )

    # ======================================
    # Recommendations
    # ======================================

    if attrition_rate > 20:

        insights.append(
            "🚨 High attrition detected. Consider reviewing employee satisfaction and retention policies."
        )

    if overtime > 50:

        insights.append(
            "⚠️ High overtime rate detected. Monitor employee workload to reduce burnout."
        )

    if best_score < 3:

        insights.append(
            "📈 Employee performance is below expectations. Training programs are recommended."
        )

    if average_salary < 8000:

        insights.append(
            "💵 Salary levels appear relatively low. Review compensation policies to improve retention."
        )

    return insights