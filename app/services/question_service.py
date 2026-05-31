from app.ai.retrieval import retrieve_relevant_chunks
from app.ai.answering import generate_answer


class QuestionService:
    def ask(self, document_id: int, question: str) -> dict:
        chunks = retrieve_relevant_chunks(question=question, document_id=document_id)
        answer = generate_answer(question=question, chunks=chunks)

        return {"answer": answer, "relevant_chunks": chunks}
