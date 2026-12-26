from app.database.connection import SessionLocal
from app.services.vector_search_service import search_similar_chunks

db = SessionLocal()

questions = [
    "What are the requirements for graduation clearance and library book submission?",
    "What is the tuition fee for next semester?",
]

thresholds = [0.40, 0.45, 0.48, 0.50, 0.52, 0.55]

try:
    for question in questions:
        print(f"\nQUESTION: {question}")

        for threshold in thresholds:
            results = search_similar_chunks(
                query=question,
                db=db,
                document_id=2,
                top_k=5,
                similarity_threshold=threshold,
            )

            print(
                f"Threshold: {threshold:.2f} | "
                f"Accepted chunks: {len(results)}"
            )

finally:
    db.close()