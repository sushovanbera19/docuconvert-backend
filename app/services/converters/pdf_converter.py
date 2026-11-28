
from pathlib import Path

from pypdf import PdfReader
from reportlab.pdfgen import canvas

from app.services.converters.common import libreoffice_convert


def pdf_to_text(source: Path, output: Path) -> Path:

    # Read the PDF
    reader = PdfReader(str(source))

    # Extract text from every page
    extracted_text = []

    for page in reader.pages:
        text = page.extract_text() or ""
        extracted_text.append(text)

    # Create output folder
    output.parent.mkdir(parents=True, exist_ok=True)

    # Save extracted text
    output.write_text(
        "\n\n".join(extracted_text),
        encoding="utf-8"
    )

    return output


def pdf_to_word(source: Path, output: Path) -> Path:

    # Convert PDF to DOCX using LibreOffice
    result = libreoffice_convert(
        source=source,
        target_ext="docx",
        output_dir=output.parent
    )

    if result != output:
        result.replace(output)

    return output


def pdf_to_excel(source: Path, output: Path) -> Path:

    # Convert PDF to XLSX using LibreOffice
    result = libreoffice_convert(
        source=source,
        target_ext="xlsx",
        output_dir=output.parent
    )

    if result != output:
        result.replace(output)

    return output
