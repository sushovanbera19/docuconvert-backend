
from pathlib import Path
from openpyxl import load_workbook

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import landscape, A4


def excel_to_pdf(source: Path, output: Path) -> Path:

    # Read Excel workbook
    workbook = load_workbook(
        filename=str(source),
        data_only=True
    )

    styles = getSampleStyleSheet()
    elements = []

    # Process every worksheet
    for sheet in workbook.worksheets:

        elements.append(
            Paragraph(sheet.title, styles["Heading1"])
        )
        elements.append(Spacer(1, 12))

        # Read worksheet data
        data = []

        for row in sheet.iter_rows(values_only=True):

            values = [
                str(value) if value is not None else ""
                for value in row
            ]

            # Skip completely empty rows
            if any(value.strip() for value in values):
                data.append(values)

        if not data:
            elements.append(
                Paragraph("This sheet is empty.", styles["BodyText"])
            )
            elements.append(Spacer(1, 20))
            continue

        # Make all rows have the same number of columns
        max_columns = max(len(row) for row in data)

        for row in data:
            row.extend([""] * (max_columns - len(row)))

        # Create PDF table
        table = Table(
            data,
            repeatRows=1
        )

        table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ])
        )

        elements.append(table)
        elements.append(Spacer(1, 24))

    # Create output folder
    output.parent.mkdir(parents=True, exist_ok=True)

    # Generate PDF
    pdf = SimpleDocTemplate(
        str(output),
        pagesize=landscape(A4)
    )

    pdf.build(elements)

    workbook.close()

    return output
