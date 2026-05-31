from app.ai.chunking import chunk_text
from app.ai.embeddings import generate_embeddings
from app.ai.summarizer import generate_summary
from app.ai.vector_store import store_document_chunks
from app.models.document import Document


class DocumentProcessingService:
    def process_document(self, document: Document):  # -> Dict:
        chunks = chunk_text(document.content)
        embeddings = generate_embeddings(chunks)
        store_document_chunks(
            document_id=document.id, chunks=chunks, embeddings=embeddings
        )
        summary = generate_summary(document.content)

        return {
            "chunks": chunks,
            "embeddings": embeddings,
            "summary": summary,
        }
