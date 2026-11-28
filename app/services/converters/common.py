from pathlib import Path
import subprocess


def libreoffice_convert(
    source: Path,
    target_ext: str,
    output_dir: Path
) -> Path:

    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        subprocess.run(
            [
                "libreoffice",
                "--headless",
                "--convert-to",
                target_ext.lstrip("."),
                "--outdir",
                str(output_dir),
                str(source)
            ],
            check=True,
            capture_output=True,
            timeout=120
        )

    except FileNotFoundError:
        raise RuntimeError(
            "LibreOffice is not installed or not available in PATH"
        )

    except subprocess.CalledProcessError as exc:
        error = exc.stderr or exc.stdout or b"Conversion failed"

        raise RuntimeError(
            error.decode(errors="ignore")[:400]
        )

    result = output_dir / f"{source.stem}.{target_ext.lstrip('.')}"

    if not result.exists():
        raise RuntimeError("Conversion output was not created")

    return result