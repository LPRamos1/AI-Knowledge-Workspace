import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import (
    StaticPool,
)  # <-- IMPORTANTE: Mantém a conexão aberta na memória
from fastapi.testclient import TestClient

from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.repositories.document_repository import DocumentRepository
from app.schemas.document import DocumentCreate

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """Cria uma nova tabela de testes para cada função de teste."""
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """Injeta o banco de dados de teste de forma segura na API do FastAPI."""

    # A função override precisa retornar a mesma sessão ativa (db_session) que já tem as tabelas
    def _get_db_override():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = _get_db_override
    with TestClient(app) as test_client:
        yield test_client
    # Limpa os overrides após o fim de cada teste para não sujar os próximos
    app.dependency_overrides.clear()


def test_create_document_repository(db_session):
    repo = DocumentRepository()
    document_data = DocumentCreate(
        title="Test Document", content="Just a text to test."
    )

    created_doc = repo.create(db=db_session, document_data=document_data)

    assert created_doc.id is not None
    assert created_doc.title == "Test Document"
    assert created_doc.status == "PENDING"


def test_get_documents_empty(client):
    response = client.get("/documents/")
    assert response.status_code == 200
    assert response.json() == []


def test_get_document_not_found(client):
    response = client.get("/documents/999")
    assert response.status_code == 404
    assert (
        response.json()["detail"] == "Documento não encontrado"
        or "not found" in response.json()["detail"].lower()
    )
