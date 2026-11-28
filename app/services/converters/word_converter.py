
from pathlib import Path
from docx import Document

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from xml.sax.saxutils import escape


def docx_to_pdf(source: Path, output: Path) -> Path:

    # Read the Word document
    document = Document(str(source))

    # Get PDF text styles
    styles = getSampleStyleSheet()

    # Store PDF content
    elements = []

    # Read every paragraph from Word
    for paragraph in document.paragraphs:

        text = paragraph.text.strip()

        if not text:
            continue

        safe_text = escape(text)

        # Safely get the paragraph style name
        style = paragraph.style
        style_name = getattr(style, "name", "") or ""

        # Check whether this paragraph is a heading
        if style_name.startswith("Heading"):
            elements.append(
                Paragraph(safe_text, styles["Heading2"])
            )
        else:
            elements.append(
                Paragraph(safe_text, styles["BodyText"])
            )

        elements.append(Spacer(1, 0.15 * inch))

    # Handle an empty Word document
    if not elements:
        elements.append(
            Paragraph("Empty Word document", styles["BodyText"])
        )

    # Create output folder
    output.parent.mkdir(parents=True, exist_ok=True)

    # Generate PDF
    pdf = SimpleDocTemplate(str(output))
    pdf.build(elements)

    return output
