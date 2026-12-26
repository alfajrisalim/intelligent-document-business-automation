
import requests
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.document_chunk import DocumentChunk


EMBEDDING_MODEL = "nomic-embed-text"
EMBEDDING_DIMENSIONS = 768


def generate_embedding(text: str) -> list[float]:
    url = f"{settings.ollama_base_url}/api/embeddings"

    payload = {
        "model": EMBEDDING_MODEL,
        "prompt": text,
    }

    response = requests.post(
        url,
        json=payload,
        timeout=120,
    )
    response.raise_for_status()

    embedding = response.json()["embedding"]

    if len(embedding) != EMBEDDING_DIMENSIONS:
        raise ValueError(
            f"Expected {EMBEDDING_DIMENSIONS} dimensions, "
            f"got {len(embedding)}"
        )

    return embedding


def generate_document_embeddings(
    document_id: int,
    db: Session,
) -> dict:
    chunks = (
        db.query(DocumentChunk)
        .filter(
            DocumentChunk.document_id == document_id,
            DocumentChunk.embedding.is_(None),
        )
        .order_by(DocumentChunk.chunk_index)
        .all()
    )

    if not chunks:
        return {
            "document_id": document_id,
            "message": "No chunks require embedding",
            "embedded_chunks": 0,
        }

    try:
        for chunk in chunks:
            chunk.embedding = generate_embedding(chunk.content)

        db.commit()

        return {
            "document_id": document_id,
            "embedded_chunks": len(chunks),
            "model": EMBEDDING_MODEL,
            "dimensions": EMBEDDING_DIMENSIONS,
        }

    except Exception:
        db.rollback()
        raise
