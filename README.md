# 🧠 AI Knowledge Workspace

A backend-focused AI platform for document processing and intelligent retrieval. Users can store documents, generate AI summaries, and query content using a full RAG (Retrieval-Augmented Generation) pipeline.

## 📌 Project Status

**V1 complete.** Active development — V2 will introduce authentication, multi-user support, PDF ingestion, and background processing.

## 🚀 Features

* **Intelligent Pipeline:** Document ingestion with automatic AI processing pipeline.
* **Automated Summarization:** Automatic summary generation via LLM (Groq / LLaMA 3.1).
* **Semantic Search:** Semantic search using vector embeddings (`sentence-transformers`).
* **Context-Grounded Q&A:** RAG-based Q&A: ask questions and receive context-grounded answers.
* **Relational Storage:** Full CRUD operations with PostgreSQL.
* **Vector Store:** Vector storage with ChromaDB (persistent local).
* **Input Validation:** Data integrity enforced with Pydantic.
* **Clean Architecture:** Service layer and repository pattern for clean architecture separation.
* **Database Lifecycle:** Database migrations managed with Alembic.
* **Containerization:** Containerized database environment using Docker.

## 🛠️ Tech Stack

| Layer | Technology / Framework |
| :--- | :--- |
| **Framework** | FastAPI |
| **Database** | PostgreSQL (Docker) |
| **ORM** | SQLAlchemy 2.0 |
| **Migrations** | Alembic |
| **Validation** | Pydantic v2 |
| **Vector DB** | ChromaDB |
| **Embeddings** | sentence-transformers (`all-MiniLM-L6-v2`) |
| **LLM Engine** | Groq API (`LLaMA 3.1 8B`) |
| **Server** | Uvicorn |
| **Testing** | Pytest |

## ⚙️ Architecture

```text
Client Request
  ➔ FastAPI Routes
  ➔ Pydantic Schemas (validation)
  ➔ Service Layer
  ➔ Repository Layer (PostgreSQL / SQLAlchemy)
  ➔ AI Processing Pipeline
      ├── Chunking
      ├── Embedding Generation
      ├── ChromaDB Storage
      └── Summary Generation (Groq LLM)
  ➔ Response
```
## 📦 Project Structure

```text
app/
├── ai/
│   ├── answering.py                 # RAG answer generation (Groq LLM)
│   ├── chunking.py                  # Text splitting logic
│   ├── embeddings.py                # Embedding generation (sentence-transformers)
│   ├── retrieval.py                 # Semantic retrieval from ChromaDB
│   ├── summarizer.py                # Summary generation (Groq LLM)
│   └── vector_store.py              # ChromaDB client and operations
├── api/
│   └── routes/
│       └── document_routes.py
├── core/
│   └── config.py                    # Pydantic Settings (.env)
├── db/
│   ├── base.py
│   └── session.py
├── models/
│   └── document.py
├── repositories/
│   └── document_repository.py
├── schemas/
│   ├── document.py
│   └── question.py
├── services/
│   ├── document_service.py
│   ├── document_processing_service.py
│   └── question_service.py
└── main.py
tests/
alembic/
docker-compose.yml
requirements.txt
.env.example
```

### ▶️ Running the Project

Prerequisites

Docker and Docker Compose
A Groq API key

Setup


# 1. Clone the repository
```bash
git clone https://github.com/LPRamos1/AI-Knowledge-Workspace.git
cd AI-Knowledge-Workspace
```

# 2. Configure environment variables
```bash
cp .env.example .env
# Edit .env and fill in your GROQ_API_KEY
```
# 3. Start the database
```bash
docker-compose up -d
```
# 4. Install dependencies
```bash
pip install -r requirements.txt
```

# 5. Run database migrations
```bash
alembic upgrade head
```
# 6. Start the server
```bash
uvicorn app.main:app --reload
```
- The API will be available at http://localhost:8000.
- Interactive docs at http://localhost:8000/docs.

Environment Variables (.env)

PROJECT_NAME="AI Knowledge Workspace"
DATABASE_URL="postgresql://postgres:postgres@localhost:5432/ai_workspace"
GROQ_API_KEY="your_groq_api_key_here"

### 🔌 API Endpoints

| Method   | Endpoint              | Description                                              |
| :------- | :-------------------- | :------------------------------------------------------- |
| `POST`   | `/documents/`         | Create and process a document (triggers AI pipeline)     |
| `GET`    | `/documents/`         | List all documents metadata                              |
| `GET`    | `/documents/{id}`     | Get specific document details and summary by ID          |
| `DELETE` | `/documents/{id}`     | Delete a document and purge its associated vector space  |
| `POST`   | `/documents/{id}/ask` | Query the document content via semantic similarity (RAG) |

### 📥 Example Requests

1. Create a document
   ` POST /documents/`

```JSON
{
  "title": "Introduction to Machine Learning",
  "content": "Machine learning is a subset of artificial intelligence..."
}
```

2. Ask a question
   `POST /documents/1/ask`

```json
{
  "question": "What is machine learning?"
}
```

### 📤 Example Responses

Document created

```json
  "id": 1,
  "title": "Introduction to Machine Learning",
  "content": "Machine learning is a subset of artificial intelligence...",
  "summary": "An overview of machine learning as a branch of AI focused on...",
  "status": "COMPLETED",
  "created_at": "2025-01-01T12:00:00Z",
  "updated_at": "2025-01-01T12:00:00Z"
```

Question answered

```json
  "question": "What is machine learning?",
  "answer": "Machine learning is a subset of artificial intelligence that enables systems to learn from data.",
  "relevant_chunks": ["Machine learning is a subset of artificial intelligence..."]
```

### 🧪 Tests

```bash
pytest tests/
```

### 🎯 Purpose

Built to develop practical backend and AI engineering skills, focusing on:

- Backend architecture (Repository Pattern, Service Layer, Dependency Injection)
- REST API design with FastAPI
- RAG pipeline implementation from scratch
- Vector database integration
- LLM API usage and prompt engineering
- Database integration and migrations
- Clean code and separation of concerns

### 📚 Key Learnings

- Structuring modular FastAPI applications
- SQLAlchemy 2.0 ORM with typed mappings
- Repository Pattern for database abstraction
- End-to-end RAG pipeline: chunking → embeddings → retrieval → generation
- ChromaDB for persistent vector storage
- Prompt engineering for factual, context-bounded LLM responses
- Alembic for schema migrations
- Containerization with Docker

### 🚧 Limitations

- No authentication or multi-user support
- Synchronous processing (document ingestion blocks the request)
- Character-based chunking without overlap
- No PDF ingestion — text content only
- No pagination on list endpoints

### 🔮 Roadmap

V2 — Production Foundations

JWT authentication and multi-user support
PDF upload and parsing
Background processing (Celery + Redis)
Dockerized full application

V3 — Scalable AI Platform

Hybrid search and re-ranking
pgvector evaluation
Structured logging and monitoring
Conversation memory and advanced RAG techniques
