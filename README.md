# Intelligent Document & Business Automation Platform

An AI-powered document processing platform built with FastAPI, PostgreSQL, pgvector, and Ollama. The project focuses on automated PDF processing, vector-based document retrieval, and Retrieval-Augmented Generation (RAG).

This is an ongoing engineering portfolio project focused on building a maintainable backend architecture and exploring practical AI automation workflows.

## Project Overview

The platform processes uploaded PDF documents through a document pipeline:

1. Upload and validate PDF files.
2. Extract text from PDF pages.
3. Split extracted text into manageable chunks.
4. Generate vector embeddings using Ollama.
5. Store document chunks and embeddings in PostgreSQL with pgvector.
6. Retrieve relevant content using semantic similarity search.
7. Generate context-grounded answers using a local LLM.

## Current Features

- PDF upload through FastAPI.
- PDF file validation (extension, content type, signature, and size).
- PDF text extraction with pypdf.
- Text chunking with configurable chunk size and overlap.
- Embedding generation using `nomic-embed-text`.
- Vector storage using PostgreSQL and pgvector.
- Semantic search using cosine distance.
- Retrieval-Augmented Generation using `llama3.2`.
- Basic context relevance validation.
- Document processing status tracking.
- Database schema management using Alembic.
- Unit tests for PDF validation.

## Technology Stack

| Category | Technology |
|---|---|
| Language | Python 3.11 |
| API Framework | FastAPI |
| Database | PostgreSQL 16 |
| Vector Search | pgvector |
| ORM | SQLAlchemy 2.0 |
| Database Migration | Alembic |
| PDF Processing | pypdf |
| LLM Runtime | Ollama |
| Generation Model | llama3.2 |
| Embedding Model | nomic-embed-text |
| Containerization | Docker Compose |
| Testing | pytest |

## System Architecture

```text
                  PDF Document
                       |
                       v
               FastAPI Upload API
                       |
                       v
                File Validation
                       |
                       v
                PDF Text Extraction
                       |
                       v
                  Text Chunking
                       |
                       v
              Embedding Generation
                  (Ollama)
                       |
                       v
              PostgreSQL + pgvector
                       |
                       v
                Semantic Search
                       |
                       v
              Context Relevance Check
                       |
                       v
                  Local LLM
                  (Ollama)
                       |
                       v
                 RAG Response
```

## Project Structure

```text
.
|-- app/
|   |-- api/
|   |   `-- routes/
|   |       |-- ai.py
|   |       `-- documents.py
|   |-- core/
|   |   `-- config.py
|   |-- database/
|   |-- models/
|   |-- schemas/
|   |-- services/
|   |-- utils/
|   `-- main.py
|-- migrations/
|-- scripts/
|   |-- run_document_pipeline_check.py
|   |-- run_rag_check.py
|   |-- run_vector_search_check.py
|   `-- simulate_pipeline_failure.py
|-- tests/
|   |-- integration/
|   `-- unit/
|       `-- test_pdf_validator.py
|-- evaluation/
|-- n8n/
|-- .env.example
|-- .gitignore
|-- alembic.ini
|-- docker-compose.yml
|-- pytest.ini
|-- requirements.txt
|-- requirements-dev.txt
`-- README.md
```

## Prerequisites

- Windows 10/11
- Python 3.11
- Docker Desktop
- Ollama

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```

### 4. Configure environment variables

Create a local `.env` file based on `.env.example`:

```powershell
Copy-Item .env.example .env
```

Configure the PostgreSQL and Ollama settings in `.env`.

Example local configuration:

```env
POSTGRES_DB=ai_automation
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_local_password
POSTGRES_HOST=127.0.0.1
POSTGRES_PORT=5433

LLM_PROVIDER=ollama
LLM_MODEL=llama3.2
OLLAMA_BASE_URL=http://localhost:11434
```

Use your own secure local password. Do not commit `.env` to Git.

### 5. Start PostgreSQL with pgvector

```powershell
docker compose up -d
```

Check the container:

```powershell
docker compose ps
```

### 6. Install Ollama models

Install Ollama, then run:

```powershell
ollama pull llama3.2
ollama pull nomic-embed-text
```

Make sure the Ollama service is running.

### 7. Apply database migrations

```powershell
alembic upgrade head
```

### 8. Start the API

```powershell
uvicorn app.main:app --reload
```

API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI: http://127.0.0.1:8000/openapi.json

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/documents/upload` | Upload and validate a PDF |
| POST | `/documents/{document_id}/process` | Extract text, create chunks, and generate embeddings |
| POST | `/ai/generate` | Generate an LLM response |
| POST | `/ai/ask` | Ask questions using document-based RAG |
| GET | `/health` | Application health check |
| GET | `/health/db` | Database connectivity check |

## Testing

Run the unit test suite:

```powershell
pytest -v
```

Current unit test coverage includes:

- Valid PDF upload.
- Invalid file extension.
- Invalid PDF signature.
- File size limit validation.

Manual verification scripts are available in `scripts/`.

## Current Implementation Status

| Component | Status |
|---|---|
| FastAPI application | Implemented |
| PostgreSQL integration | Implemented |
| Database migrations | Implemented |
| PDF upload and validation | Implemented |
| PDF text extraction | Implemented |
| Document chunking | Implemented |
| Embedding generation | Implemented |
| pgvector semantic search | Implemented |
| RAG question answering | Implemented |
| Basic relevance validation | Implemented |
| Automated agent tool calling | Planned |
| n8n workflow integration | Planned |
| Human-in-the-loop automation | Planned |
| RAG evaluation framework | Planned |

## Limitations

- This project is currently developed and tested in a local environment.
- LLM and embedding inference depend on locally available Ollama models.
- Retrieval quality depends on document content, chunking strategy, and similarity thresholds.
- The current automated test suite covers PDF validation; broader service and integration tests are still needed.
- The platform has not yet undergone production-scale load, security, or reliability testing.

## Future Improvements

- Structured information extraction from invoices and business documents.
- AI agent with controlled tool calling.
- n8n workflow orchestration.
- Human approval workflows.
- RAG evaluation datasets and retrieval metrics.
- Improved observability, error handling, and retry mechanisms.
- Authentication, authorization, and API security.
- Integration and end-to-end testing.

## Project Purpose

This project is part of an ongoing effort to explore Data Engineering, Backend Engineering, and AI Automation through practical system development.
