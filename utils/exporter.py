"""
==========================================
HR Analytics Dashboard
Export Module
Author : Doha Elamime
==========================================
"""

import io
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


# ==========================================
# Export CSV
# ==========================================

def export_csv(df):
    """
    Export DataFrame to CSV.
    """

    return df.to_csv(index=False).encode("utf-8")


# ==========================================
# Export Excel
# ==========================================

def export_excel(df):
    """
    Export DataFrame to Excel.
    """

    output = io.BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            sheet_name="Employees",
            index=False
        )

    return output.getvalue()


# ==========================================
# Export PDF
# ==========================================

def export_pdf(df):
    """
    Export HR Report to PDF.
    """

    output = io.BytesIO()

    document = SimpleDocTemplate(output)

    styles = getSampleStyleSheet()

    elements = []

    # ======================================
    # Title
    # ======================================

    elements.append(
        Paragraph(
            "<b>HR Analytics Dashboard Report</b>",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))

    # ======================================
    # Summary
    # ======================================

    summary = [

        ["Metric", "Value"],

        ["Total Employees", len(df)],

        ["Departments", df["Department"].nunique()],

        ["Average Salary", f"${df['Salary'].mean():,.2f}"],

        ["Average Age", f"{df['Age'].mean():.1f}"],

        ["Average Performance", f"{df['PerformanceScore'].mean():.2f}"],

        [
            "Attrition Rate",
            f"{(df['Attrition']=='Yes').mean()*100:.2f}%"
        ]

    ]

    table = Table(summary)

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),

            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("GRID", (0, 0), (-1, -1), 1, colors.black),

            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

            ("ALIGN", (0, 0), (-1, -1), "CENTER"),

            ("BOTTOMPADDING", (0, 0), (-1, 0), 8)

        ])

    )

    elements.append(table)

    elements.append(Spacer(1, 20))

    # ======================================
    # Department Summary
    # ======================================

    elements.append(
        Paragraph(
            "<b>Employees by Department</b>",
            styles["Heading2"]
        )
    )

    department = (
        df["Department"]
        .value_counts()
        .reset_index()
    )

    department.columns = [
        "Department",
        "Employees"
    ]

    data = [department.columns.tolist()]

    data += department.values.tolist()

    table = Table(data)

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),

            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("GRID", (0, 0), (-1, -1), 1, colors.black),

            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

            ("ALIGN", (0, 0), (-1, -1), "CENTER")

        ])

    )

    elements.append(table)

    elements.append(Spacer(1, 20))

    # ======================================
    # Footer
    # ======================================

    elements.append(

        Paragraph(

            "Generated automatically by HR Analytics Dashboard",

            styles["Italic"]

        )

    )

    document.build(elements)

    pdf = output.getvalue()

    output.close()

    return pdf