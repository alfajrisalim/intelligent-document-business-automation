
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from fastapi import Depends

from app.database.dependencies import get_db
from app.schemas.ai import RAGQuestionRequest, RAGAnswerResponse
from app.services.rag_service import generate_rag_answer

from app.services.ollama_service import generate_response
import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/ai",
    tags=["AI"],
)


class PromptRequest(BaseModel):
    prompt: str


@router.post("/generate")
def generate_ai_response(request: PromptRequest):
    try:
        response = generate_response(request.prompt)

        return {
            "prompt": request.prompt,
            "response": response,
            "model": "llama3.2",
        }

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"LLM service error: {str(error)}",
        )

@router.post("/ask", response_model=RAGAnswerResponse)
def ask_document(
    request: RAGQuestionRequest,
    db: Session = Depends(get_db),
):
    try:
        result = generate_rag_answer(
            question=request.question,
            db=db,
            document_id=request.document_id,
            top_k=request.top_k,
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception:
        logger.exception("RAG API failed")
        raise HTTPException(
            status_code=502,
            detail="Failed to generate an answer from the document.",
        )
