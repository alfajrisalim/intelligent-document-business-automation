
from app.database.connection import SessionLocal
from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.services.chunk_service import extract_and_save_chunks


DOCUMENT_ID = 2

db = SessionLocal()

try:
    result = extract_and_save_chunks(
        document_id=DOCUMENT_ID,
        db=db,
    )

    print("\nPIPELINE RESULT:")
    print(result)

    document = db.query(Document).filter(
        Document.id == DOCUMENT_ID
    ).first()

    chunks = db.query(DocumentChunk).filter(
        DocumentChunk.document_id == DOCUMENT_ID
    ).order_by(DocumentChunk.chunk_index).all()

    print("\nDOCUMENT STATUS:")
    print(document.status)

    print("\nCHUNK VERIFICATION:")
    for chunk in chunks:
        print({
            "chunk_id": chunk.id,
            "chunk_index": chunk.chunk_index,
            "has_embedding": chunk.embedding is not None,
            "embedding_dimensions": (
                len(chunk.embedding)
                if chunk.embedding is not None
                else 0
            ),
        })

    print("\nTOTAL CHUNKS:", len(chunks))
    print(
        "ALL EMBEDDINGS VALID:",
        all(
            chunk.embedding is not None
            and len(chunk.embedding) == 768
            for chunk in chunks
        ),
    )

finally:
    db.close()
