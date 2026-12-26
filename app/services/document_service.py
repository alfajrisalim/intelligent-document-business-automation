from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.models.document import Document

UPLOAD_DIR = Path("storage/uploads/documents")


async def save_uploaded_file(file: UploadFile, db: Session) -> dict:
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    stored_filename = f"{uuid4().hex}.pdf"
    file_path = UPLOAD_DIR / stored_filename

    content = await file.read()
    file_path.write_bytes(content)

    document = Document(
        filename=file.filename,
        file_type="pdf",
        file_size=len(content),
        file_path=file_path.as_posix(),
        status="uploaded",
    )

    try:
        db.add(document)
        db.commit()
        db.refresh(document)
    except Exception:
        db.rollback()
        file_path.unlink(missing_ok=True)
        raise

    return {
        "document_id": document.id,
        "original_filename": document.filename,
        "stored_filename": stored_filename,
        "file_path": document.file_path,
        "file_size": document.file_size,
        "file_type": document.file_type,
        "status": document.status,
    }
