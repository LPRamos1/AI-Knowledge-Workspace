from groq import Groq
from app.core.config import settings

client = Groq(api_key=settings.groq_api_key)


def generate_answer(question: str, chunks: list) -> str:
    """
    Synthesizes a precise, context-bounded answer based on the provided document chunks
    using the Retrieval-Augmented Generation (RAG) framework.
    """

    if not chunks:
        return "System Error: No relevant context was retrieved to answer this query."

    # Normalize data structure if the vector store returns a nested list [[str]]
    if isinstance(chunks[0], list):
        chunks = chunks[0]

    # Sanitize and compile text segments into a single context block
    sanitized_chunks = [str(chunk).strip() for chunk in chunks if chunk]

    if not sanitized_chunks:
        return "System Error: Retrieved context chunks contain empty data."

    context_block = "\n\n".join(sanitized_chunks)

    try:
        # Execute the chat completion with a strict system instruction set
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an elite, highly precise virtual assistant. "
                        "Your sole task is to answer the user's question by strictly adhering to the provided context.\n\n"
                        "Operational Constraints:\n"
                        "1. Concision: Answer in exactly ONE short, direct sentence. Do not elaborate or provide background unless asked.\n"
                        "2. Factuality: Rely ONLY on the facts explicitly stated within the context. "
                        "If the answer cannot be definitively derived from the text, reply exactly with: 'Not enought information'.\n"
                        "3. Localization: Always output the final answermatching the language of the source documents and user queries.\n"
                        "4. Tone: Be strictly objective. Do not include any pleasantries, greetings, or prefixes like 'Based on the text...'. Go straight to the point."
                    ),
                },
                {
                    "role": "user",
                    "content": f'CONTEXT:\n"""\n{context_block}\n"""\n\nQUERY:\n{question}',
                },
            ],
            temperature=0.1,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Execution Error during LLM inference: {str(e)}"
