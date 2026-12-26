
from unittest.mock import patch

from app.database.connection import SessionLocal
from app.models.document import Document
from app.services.chunk_service import extract_and_save_chunks


DOCUMENT_ID = 2

db = SessionLocal()

try:
    with patch(
        "app.services.chunk_service.generate_document_embeddings",
        side_effect=RuntimeError("Simulated embedding failure"),
    ):
        try:
            extract_and_save_chunks(
                document_id=DOCUMENT_ID,
                db=db,
            )
        except RuntimeError as error:
            print("EXPECTED ERROR:", error)

    document = db.query(Document).filter(
        Document.id == DOCUMENT_ID
    ).first()

    print("DOCUMENT STATUS:", document.status)

finally:
    db.close()
