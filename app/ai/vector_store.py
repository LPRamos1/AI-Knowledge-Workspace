import chromadb

client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="documents")


def store_document_chunks(
    document_id: int, chunks: list[str], embeddings: list[list[float]]
) -> None:
    ids = [f"{document_id}_{index}" for index in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=[{"document_id": document_id} for _ in chunks],
    )


def get_collection():
    return collection


def delete_document_chunks(document_id: int) -> None:
    """
    Removes all vectorized chunks associated with a specific document_id
    from the ChromaDB collection to prevent data leakage.
    """
    try:
        collection.delete(where={"document_id": document_id})
        print(f" LOG: Vector space successfully cleared for document_id: {document_id}")
    except Exception as e:
        print(
            f" ERROR: Failed to clear vector space for document_id {document_id}: {str(e)}"
        )
