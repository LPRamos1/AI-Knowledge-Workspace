from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.document import Document
from app.schemas.document import DocumentCreate


class DocumentRepository:

    def create(self, db: Session, document_data: DocumentCreate) -> Document:

        document = Document(title=document_data.title, content=document_data.content)

        db.add(document)
        db.commit()
        db.refresh(document)

        return document

    def get_all(self, db: Session) -> list[Document]:
        statement = select(Document)
        documents = db.execute(statement)
        return documents.scalars().all()

    def get_by_id(self, db: Session, document_id: int) -> Document | None:
        statement = select(Document).where(Document.id == document_id)
        result = db.execute(statement)
        return result.scalar_one_or_none()

    def delete(self, db: Session, document: Document) -> None:
        db.delete(document)
        db.commit()
