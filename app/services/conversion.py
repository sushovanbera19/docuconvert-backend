from pathlib import Path
import subprocess
import tempfile
from pypdf import PdfReader
from docx import Document
from openpyxl import Workbook
from reportlab.pdfgen import canvas
# reportlab is added below in requirements; retained here for text-to-PDF output.

EXTENSIONS = {
    "doc2pdf": {"doc","docx","odt","rtf"},
    "pdf2doc": {"pdf"},
    "xls2pdf": {"xls","xlsx","csv"},
    "ppt2pdf": {"ppt","pptx"},
    "img2pdf": {"jpg","jpeg","png"},
    "txt2pdf": {"txt"},
    "pdf2txt": {"pdf"},
    "pdf2xls": {"pdf"},
}
OUTPUTS = {"doc2pdf":"pdf","xls2pdf":"pdf","ppt2pdf":"pdf","img2pdf":"pdf","txt2pdf":"pdf","pdf2doc":"docx","pdf2xls":"xlsx","pdf2txt":"txt"}

def _libreoffice_convert(src: Path, target_ext: str, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        subprocess.run(
            ["libreoffice", "--headless", "--convert-to", target_ext.lstrip("."), "--outdir", str(output_dir), str(src)],
            check=True, capture_output=True, timeout=120
        )
    except FileNotFoundError:
        raise RuntimeError("LibreOffice is not installed or not available in PATH")
    except subprocess.CalledProcessError as exc:
        raise RuntimeError((exc.stderr or exc.stdout or b"LibreOffice conversion failed").decode(errors="ignore")[:400])
    result = output_dir / f"{src.stem}.{target_ext.lstrip('.')}"
    if not result.exists():
        raise RuntimeError("Conversion output was not created; check whether this format is supported")
    return result

def convert_file(tool: str, source: Path, output: Path) -> Path:
    ext = OUTPUTS[tool]
    output.parent.mkdir(parents=True, exist_ok=True)
    if tool in {"doc2pdf","xls2pdf","ppt2pdf","pdf2doc","pdf2xls"}:
        return _libreoffice_convert(source, ext, output.parent)
    if tool == "pdf2txt":
        reader = PdfReader(str(source))
        output.write_text("\n\n".join(page.extract_text() or "" for page in reader.pages), encoding="utf-8")
        return output
    if tool == "txt2pdf":
        # Generate a simple text PDF without relying on a system office suite.
        c = canvas.Canvas(str(output))
        y = 800
        for line in source.read_text(encoding="utf-8", errors="replace").splitlines():
            if y < 45:
                c.showPage()
                y = 800
            c.drawString(40, y, line[:110])
            y -= 14
        c.save()
        return output
    if tool == "img2pdf":
        # LibreOffice handles common image formats when installed.
        return _libreoffice_convert(source, "pdf", output.parent)
    raise RuntimeError("Unsupported conversion tool")
