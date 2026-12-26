from pydantic import BaseModel, Field


class RAGQuestionRequest(BaseModel):
    question: str = Field(
        min_length=1,
        description="Question about the uploaded document",
    )

    document_id: int | None = Field(
        default=None,
        gt=0,
        description="Optional document ID filter",
    )

    top_k: int = Field(
        default=3,
        ge=1,
        le=10,
        description="Number of relevant chunks to retrieve",
    )


class RAGSourceResponse(BaseModel):
    chunk_id: int
    document_id: int
    chunk_index: int
    page_number: int
    similarity: float


class RAGAnswerResponse(BaseModel):
    question: str
    answer: str
    sources: list[RAGSourceResponse]