
import logging

from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.services.pdf_extraction_service import extract_text_from_pdf
from app.services.text_chunking_service import split_text_into_chunks
from app.services.embedding_service import generate_document_embeddings


logger = logging.getLogger(__name__)


def extract_and_save_chunks(
    document_id: int,
    db: Session,
) -> dict:

    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if document is None:
        raise ValueError(
            f"Document with ID {document_id} not found"
        )

    try:
        document.status = "processing"
        db.commit()

        # 1. Extract PDF text
        result = extract_text_from_pdf(document.file_path)

        if not result["full_text"].strip():
            raise ValueError("PDF contains no extractable text")

        # 2. Remove previous chunks
        db.query(DocumentChunk).filter(
            DocumentChunk.document_id == document_id
        ).delete(synchronize_session=False)

        # 3. Generate chunks
        chunks = []
        chunk_index = 0

        for page in result["pages"]:
            page_text = page["text"].strip()

            if not page_text:
                continue

            page_chunks = split_text_into_chunks(
                text=page_text,
                chunk_size=500,
                overlap=100,
            )

            for content in page_chunks:
                chunks.append(
                    DocumentChunk(
                        document_id=document_id,
                        chunk_index=chunk_index,
                        content=content,
                        page_number=page["page_number"],
                    )
                )

                chunk_index += 1

        if not chunks:
            raise ValueError("No chunks were generated")

        # 4. Save chunks
        db.add_all(chunks)
        db.commit()

        # 5. Generate embeddings
        embedding_result = generate_document_embeddings(
            document_id=document_id,
            db=db,
        )

        # 6. Mark document as processed
        document = db.query(Document).filter(
            Document.id == document_id
        ).first()

        document.status = "processed"
        db.commit()

        return {
            "document_id": document_id,
            "status": document.status,
            "total_pages": result["total_pages"],
            "total_chunks": len(chunks),
            "total_characters": result["total_characters"],
            "embedding": embedding_result,
        }

    except Exception:
        db.rollback()

        try:
            document = db.query(Document).filter(
                Document.id == document_id
            ).first()

            if document is not None:
                document.status = "failed"
                db.commit()

        except Exception:
            db.rollback()
            logger.exception(
                "Failed to update document status to failed. "
                "Document ID: %s",
                document_id,
            )

        raise
