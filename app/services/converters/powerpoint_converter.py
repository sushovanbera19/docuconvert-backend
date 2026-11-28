
from pathlib import Path

from app.services.converters.common import libreoffice_convert


def powerpoint_to_pdf(source: Path, output: Path) -> Path:

    # Convert PowerPoint to PDF using LibreOffice
    result = libreoffice_convert(
        source=source,
        target_ext="pdf",
        output_dir=output.parent
    )

    # Rename output if necessary
    if result != output:
        result.replace(output)

    return output
