from fastapi import APIRouter, Depends, status
from fastapi.responses import Response
from fastapi.routing import request_response
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.document import DocumentCreate, DocumentResponse
from app.services.document_service import DocumentService
from app.schemas.question import QuestionRequest
from app.services.question_service import QuestionService

router = APIRouter(prefix="/documents", tags=["Documents"])
service = DocumentService()
question_service = QuestionService()


@router.post("/", response_model=DocumentResponse)
def create_document(document_data: DocumentCreate, db: Session = Depends(get_db)):
    document = service.create_document(db=db, document_data=document_data)
    return document


@router.get("/", response_model=list[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):
    documents = service.get_documents(db)
    return documents


@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(document_id: int, db: Session = Depends(get_db)):
    document = service.get_document(db=db, document_id=document_id)
    return document


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(document_id: int, db: Session = Depends(get_db)):
    service.delete_document(db=db, document_id=document_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/{document_id}/ask")
def ask_question(document_id: int, request: QuestionRequest):
    result = question_service.ask(document_id=document_id, question=request.question)
    return {
        "question": request.question,
        "answer": result["answer"],
        "relevant_chunks": result["relevant_chunks"],
    }
