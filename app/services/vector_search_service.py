
from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk
from app.services.embedding_service import generate_embedding


DEFAULT_SIMILARITY_THRESHOLD = 0.40


def search_similar_chunks(
    query: str,
    db: Session,
    document_id: int | None = None,
    top_k: int = 3,
    similarity_threshold: float = DEFAULT_SIMILARITY_THRESHOLD,
) -> list[dict]:

    if not query.strip():
        raise ValueError("Search query cannot be empty")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero")

    if not 0 <= similarity_threshold <= 1:
        raise ValueError("similarity_threshold must be between 0 and 1")

    query_embedding = generate_embedding(query)

    distance = DocumentChunk.embedding.cosine_distance(
        query_embedding
    )

    search_query = db.query(
        DocumentChunk,
        distance.label("distance"),
    ).filter(
        DocumentChunk.embedding.is_not(None)
    )

    if document_id is not None:
        search_query = search_query.filter(
            DocumentChunk.document_id == document_id
        )

    results = (
        search_query
        .order_by(distance)
        .limit(top_k)
        .all()
    )

    relevant_chunks = []

    for chunk, distance_value in results:
        similarity = 1 - float(distance_value)

        if similarity < similarity_threshold:
            continue

        relevant_chunks.append({
            "chunk_id": chunk.id,
            "document_id": chunk.document_id,
            "chunk_index": chunk.chunk_index,
            "page_number": chunk.page_number,
            "content": chunk.content,
            "distance": float(distance_value),
            "similarity": similarity,
        })

    return relevant_chunks
