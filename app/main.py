
from fastapi import FastAPI
from sqlalchemy import text

from app.database.connection import engine
from app.api.routes.documents import router as documents_router
from app.api.routes.ai import router as ai_router

app = FastAPI(
    title="Intelligent Document & Business Automation Platform",
    version="0.1.0",
)

app.include_router(documents_router)
app.include_router(ai_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/health/db")
def database_health_check():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return {"database": result.scalar()}
