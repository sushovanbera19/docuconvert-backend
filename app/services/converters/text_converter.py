
from pathlib import Path

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch


def text_to_pdf(source: Path, output: Path) -> Path:

    # Read text file
    content = source.read_text(encoding="utf-8")

    # Create output folder
    output.parent.mkdir(parents=True, exist_ok=True)

    # Create PDF
    pdf = canvas.Canvas(str(output), pagesize=A4)

    width, height = A4

    x = inch
    y = height - inch

    line_height = 16

    # Write each line into PDF
    for line in content.splitlines():

        if y < inch:
            pdf.showPage()
            y = height - inch

        pdf.drawString(x, y, line[:120])
        y -= line_height

    pdf.save()

    return output
