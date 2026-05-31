from groq import Groq
from app.core.config import settings

client = Groq(api_key=settings.groq_api_key)


def generate_summary(text: str) -> str:
    """
    Generates a high-level, structured executive summary of the provided document text
    using the Groq LLM inference engine during the document ingestion pipeline.
    """
    if not text or not text.strip():
        return "System Error: Cannot generate summary for an empty document."

    try:
        # Execute the chat completion with a polished, production-grade prompt system
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an elite AI assistant specialized in corporate and academic document analysis. "
                        "Your task is to extract and synthesize the core essence of the provided text into a clean executive summary.\n\n"
                        "Operational Constraints:\n"
                        "1. Concision: Focus exclusively on the most critical points. Do not elaborate or provide background unless asked.\n"
                        "2. Factuality: Rely ONLY on the explicitly stated facts. If the text does not contain meaningful context or data to summarize, reply exactly with: 'Not enough information'.\n"
                        "3. Localization: Always output the final answer matching the language of the source documents and user queries (e.g., if the text is in Portuguese, summarize in Portuguese).\n"
                        "4. Formatting: Go straight to the point. Never include introductory lines, conversational filler, or phrases like 'Here is a summary of the text:'."
                    ),
                },
                {
                    "role": "user",
                    "content": f'DOCUMENT CONTENT TO SUMMARIZE:\n"""\n{text.strip()}\n"""',
                },
            ],
            temperature=0.3,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Execution Error during LLM summarization inference: {str(e)}"
