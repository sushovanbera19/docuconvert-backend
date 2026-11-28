
from datetime import datetime, timedelta
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.dependencies import get_current_user
from app.Models.models import User, ConversionJob, Subscription
from app.routers.users import premium_active
from app.services.conversion import EXTENSIONS, OUTPUTS, convert_file


router = APIRouter(tags=["Conversions"])

UPLOAD_DIR = Path(settings.upload_dir)
OUTPUT_DIR = Path(settings.output_dir)

MAX_BYTES_FREE = settings.free_max_file_mb * 1024 * 1024
MAX_BYTES_PREMIUM = settings.premium_max_file_mb * 1024 * 1024


@router.post("/api/convert")
@router.post("/convert", include_in_schema=False)
async def convert(
    file: UploadFile = File(...),
    tool: str = Form(...),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # Validate conversion tool
    if tool not in EXTENSIONS:
        raise HTTPException(400, "Unknown conversion tool")

    # Validate file extension
    ext = Path(file.filename or "").suffix.lower().lstrip(".")

    if ext not in EXTENSIONS[tool]:
        raise HTTPException(
            400,
            f"File extension .{ext} is not accepted for {tool}"
        )

    # Check subscription only for file-size allowance
    premium = premium_active(db, user.id)

    # All conversion tools are available to free users
    limit_bytes = MAX_BYTES_PREMIUM if premium else MAX_BYTES_FREE

    # Check uploaded file size
    if file.size and file.size > limit_bytes:
        raise HTTPException(
            413,
            f"File limit is {settings.premium_max_file_mb if premium else settings.free_max_file_mb} MB"
        )

    data = await file.read(limit_bytes + 1)

    if len(data) > limit_bytes:
        raise HTTPException(
            413,
            f"File limit is {settings.premium_max_file_mb if premium else settings.free_max_file_mb} MB"
        )

    # Create storage directories
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Generate unique file names
    job_id = uuid4().hex

    source = UPLOAD_DIR / f"{job_id}.{ext}"
    output = OUTPUT_DIR / f"{job_id}.{OUTPUTS[tool]}"

    source.write_bytes(data)

    # Save conversion job
    job = ConversionJob(
        user_id=user.id,
        tool_code=tool,
        original_filename=(file.filename or "upload")[:255],
        input_extension=ext,
        output_extension=OUTPUTS[tool],
        input_size_bytes=len(data),
        status="processing",
        input_storage_key=str(source),
        output_storage_key=str(output),
        expires_at=datetime.now() + timedelta(minutes=30)
    )

    db.add(job)
    db.commit()

    try:
        # Perform conversion
        result_path = convert_file(tool, source, output)

        job.status = "completed"
        job.output_size_bytes = result_path.stat().st_size
        job.completed_at = datetime.now()

        # Save successful conversion
        db.commit()

        return {
            "id": job.id,
            "url": f"/files/{job_id}",
            "filename": f"{Path(file.filename or 'converted').stem}.{OUTPUTS[tool]}",
            "message": "Conversion completed successfully"
        }

    except Exception as exc:
        job.status = "failed"
        job.error_message = str(exc)[:500]
        db.commit()

        raise HTTPException(
            500,
            f"Conversion failed: {str(exc)[:250]}"
        )


@router.get("/files/{file_id}")
def download(
    file_id: str,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = db.scalar(
        select(ConversionJob).where(
            ConversionJob.user_id == user.id,
            ConversionJob.output_storage_key.like(f"%{file_id}.%"),
            ConversionJob.status == "completed"
        )
    )

    if not job or not job.output_storage_key:
        raise HTTPException(404, "Converted file not found")

    path = Path(job.output_storage_key)

    if not path.is_file():
        raise HTTPException(404, "Converted file has expired")

    return FileResponse(
        path,
        filename=f"converted.{job.output_extension}"
    )


@router.get("/api/conversions/history")
def history(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    rows = db.scalars(
        select(ConversionJob)
        .where(ConversionJob.user_id == user.id)
        .order_by(ConversionJob.id.desc())
        .limit(100)
    ).all()

    return [
        {
            "id": r.id,
            "tool": r.tool_code,
            "filename": r.original_filename,
            "output": r.output_extension,
            "status": r.status,
            "created_at": r.created_at
        }
        for r in rows
    ]
