from pathlib import Path

from app.services.converters.word_converter import docx_to_pdf
from app.services.converters.excel_converter import excel_to_pdf
from app.services.converters.powerpoint_converter import powerpoint_to_pdf

from app.services.converters.pdf_converter import (
    pdf_to_text,
    pdf_to_word,
    pdf_to_excel
)

from app.services.converters.image_converter import image_to_pdf
from app.services.converters.text_converter import text_to_pdf


EXTENSIONS = {
    "doc2pdf": {"docx"},
    "pdf2doc": {"pdf"},
    "xls2pdf": {"xlsx"},
    "ppt2pdf": {"ppt", "pptx"},
    "img2pdf": {"jpg", "jpeg", "png"},
    "txt2pdf": {"txt"},
    "pdf2txt": {"pdf"},
    "pdf2xls": {"pdf"},
}


OUTPUTS = {
    "doc2pdf": "pdf",
    "xls2pdf": "pdf",
    "ppt2pdf": "pdf",
    "img2pdf": "pdf",
    "txt2pdf": "pdf",
    "pdf2doc": "docx",
    "pdf2xls": "xlsx",
    "pdf2txt": "txt",
}


def convert_file(
    tool: str,
    source: Path,
    output: Path
) -> Path:

    output.parent.mkdir(parents=True, exist_ok=True)

    if tool == "doc2pdf":
        return docx_to_pdf(source, output)

    elif tool == "xls2pdf":
        return excel_to_pdf(source, output)

    elif tool == "ppt2pdf":
        return powerpoint_to_pdf(source, output)

    elif tool == "pdf2doc":
        return pdf_to_word(source, output)

    elif tool == "pdf2xls":
        return pdf_to_excel(source, output)

    elif tool == "pdf2txt":
        return pdf_to_text(source, output)

    elif tool == "img2pdf":
        return image_to_pdf(source, output)

    elif tool == "txt2pdf":
        return text_to_pdf(source, output)

    else:
        raise RuntimeError("Unsupported conversion tool")