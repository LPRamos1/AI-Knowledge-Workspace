from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(
    chunks: list[str],
) -> list[list[float]]:

    if not chunks:
        return []

    embeddings = model.encode(
        chunks,
        show_progress_bar=False,
    )

    if hasattr(embeddings, "tolist"):
        return embeddings.tolist()

    return embeddings
