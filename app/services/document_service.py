from fastapi import HTTPException
from sqlalchemy.orm import Session


from app.repositories.document_repository import DocumentRepository
from app.services.document_processing_service import (
    DocumentProcessingService,
)
from app.schemas.document import DocumentCreate
from app.models.document import Document
from app.ai.vector_store import delete_document_chunks


class DocumentService:

    def __init__(self):
        self.repository = DocumentRepository()
        self.processing_service = DocumentProcessingService()

    def create_document(
        self,
        db: Session,
        document_data: DocumentCreate,
    ) -> Document:
        document = self.repository.create(
            db=db,
            document_data=document_data,
        )
        try:
            processing_result = self.processing_service.process_document(document)
            document.summary = processing_result["summary"]
            document.status = "COMPLETED"

        except Exception as e:
            document.status = "FAILED"
            return document

        finally:
            db.commit()
            db.refresh(document)

        return document

    def get_documents(self, db: Session) -> list[Document]:
        return self.repository.get_all(db)

    def get_document(self, db: Session, document_id: int) -> Document:
        document = self.repository.get_by_id(db=db, document_id=document_id)
        if document is None:
            raise HTTPException(status_code=404, detail="Document not found")
        return document

    def delete_document(self, db: Session, document_id: int) -> None:
        document = self.repository.get_by_id(db=db, document_id=document_id)
        if document is None:
            raise HTTPException(status_code=404, detail="Document not found")

        delete_document_chunks(document_id=document_id)
        self.repository.delete(db=db, document=document)
