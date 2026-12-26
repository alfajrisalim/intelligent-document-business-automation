from app.database.connection import SessionLocal
from app.services.rag_service import generate_rag_answer

db = SessionLocal()

try:
    result = generate_rag_answer(
        question="What is the tuition fee and payment deadline for next semester?",
        db=db,
        document_id=2,
        top_k=5,
    )

    print("\nQUESTION:")
    print(result["question"])

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")
    print(result["sources"])

finally:
    db.close()