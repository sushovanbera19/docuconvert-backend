
from pathlib import Path

from PIL import Image


def image_to_pdf(source: Path, output: Path) -> Path:

    # Open the image
    image = Image.open(source)

    # Convert image to RGB (PDF does not support all image modes)
    if image.mode != "RGB":
        image = image.convert("RGB")

    # Create output folder
    output.parent.mkdir(parents=True, exist_ok=True)

    # Save image as PDF
    image.save(
        str(output),
        "PDF",
        resolution=100.0
    )

    image.close()

    return output
