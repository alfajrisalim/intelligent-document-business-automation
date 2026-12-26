
from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.utils.file_validator import validate_pdf_file
from app.services.document_service import save_uploaded_file
from app.services.chunk_service import extract_and_save_chunks

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    await validate_pdf_file(file)

    saved_file = await save_uploaded_file(file, db)

    return {
        "message": "PDF uploaded successfully",
        "file": saved_file,
    }


@router.post("/{document_id}/process")
def process_document(
    document_id: int,
    db: Session = Depends(get_db),
):
    result = extract_and_save_chunks(
        document_id=document_id,
        db=db,
    )

    return {
        "message": "Document processed successfully",
        "result": result,
    }
