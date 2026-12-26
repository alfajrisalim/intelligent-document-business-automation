
from sqlalchemy.orm import Session

from app.services.vector_search_service import search_similar_chunks
from app.services.ollama_service import generate_response

def validate_context_relevance(
    question: str,
    context: str,
) -> bool:

    validation_prompt = f"""
You are a document relevance evaluator.

Determine whether the DOCUMENT CONTEXT contains
information that can answer the USER QUESTION.

Rules:
1. Answer YES only if the context contains information
   that directly answers the question.
2. Answer NO if the context is unrelated or does not
   contain the requested information.
3. Do not use external knowledge.
4. Return only YES or NO.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Your decision:
"""

    result = generate_response(validation_prompt).strip().upper()

    return result == "YES"

def generate_rag_answer(
    question: str,
    db: Session,
    document_id: int | None = None,
    top_k: int = 3,
) -> dict:

    if not question.strip():
        raise ValueError("Question cannot be empty")

    # 1. Retrieve relevant document chunks
    retrieved_chunks = search_similar_chunks(
        query=question,
        db=db,
        document_id=document_id,
        top_k=top_k,
    )

    if not retrieved_chunks:
        return {
            "question": question,
            "answer": "No relevant document content was found.",
            "sources": [],
        }

    # 2. Build context from retrieved chunks
    context = "\n\n".join(
        [
            f"[Chunk {chunk['chunk_index']}]\n{chunk['content']}"
            for chunk in retrieved_chunks
        ]
    )
    # 2.1 Validate context relevance
    is_relevant = validate_context_relevance(
        question=question,
        context=context,
    )

    if not is_relevant:
        return {
            "question": question,
            "answer": "The uploaded document does not contain sufficient information to answer this question.",
            "sources": [],
        }

    # 3. Build grounded prompt

    prompt = f"""
You are a document question-answering assistant.

Your task is to answer the user's question using the document context below.

STRICT INSTRUCTIONS:
1. Read all provided context carefully.
2. Identify every piece of information relevant to the question.
3. Include all relevant requirements, conditions, dates, and procedures.
4. Do not skip important details.
5. Do not invent information that is not present in the context.
6. Do not replace the answer with links. Links may only be included as additional references.
7. If the context does not contain the answer, say so explicitly.
8. Answer in the same language as the user's question.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Provide a complete and structured answer:
"""


    # 4. Generate answer using Ollama
    answer = generate_response(prompt)

    # 5. Return answer and source references
    sources = [
        {
            "chunk_id": chunk["chunk_id"],
            "document_id": chunk["document_id"],
            "chunk_index": chunk["chunk_index"],
            "page_number": chunk["page_number"],
            "similarity": chunk["similarity"],
        }
        for chunk in retrieved_chunks
    ]

    return {
        "question": question,
        "answer": answer,
        "sources": sources,
    }
