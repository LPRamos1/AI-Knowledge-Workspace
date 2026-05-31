from app.ai.embeddings import generate_embeddings
from app.ai.vector_store import get_collection


def retrieve_relevant_chunks(
    question: str,
    document_id: int,
    top_k: int = 3,
) -> list[str]:
    collection = get_collection()
    question_embedding = generate_embeddings([question])[0]

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k,
        where={"document_id": document_id},
    )

    documents = results.get("documents", [])
    if not documents:
        return []
    return documents[0]
