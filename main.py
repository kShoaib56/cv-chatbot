from services.search_service import search_documents
from services.openai_service import ask_ai
from services.cosmos_service import get_history, save_message

SESSION_ID: str = "session-123"


def main() -> None:
    """Run the CV chatbot CLI loop with search, AI, and memory."""
    print("CV Chatbot with memory")

    while True:
        query = input("Ask: ")

        # Get previous chat history.
        history = get_history(SESSION_ID)

        # Retrieve matching CV content from Azure AI Search.
        docs = search_documents(query)

        if isinstance(docs, str):
            print("\nSearch error:", docs)
            continue

        if not docs:
            print("\nNo CV context found for that query.")
            continue

        context = "\n".join(docs)

        lower_query = query.lower()
        if any(word in lower_query for word in ["improve", "suggest", "better", "review"]):
            prompt = f"""
You are a CV improvement expert.

Based on the following CV information, provide a professional review and specific suggestions.
Focus on structure, clarity, skills, certifications, achievements, and overall presentation.
If the CV is missing any key sections, recommend them.
If information is already strong, explain why and what to keep.

Chat History:
{history}

Context:
{context}

Question: {query}

Answer with actionable recommendations and concise examples.
"""
        else:
            prompt = f"""
You are an AI assistant answering questions about a CV.

Use ONLY the provided context.

If asked about skills, experience, name, or education:
You MUST extract them from context if present.

If missing, say "Not mentioned in CV".

Chat History:
{history}

Context:
{context}

Question: {query}

Answer clearly with structured sections (Name, Skills, Experience).
"""

        response = ask_ai(prompt)

        save_message(SESSION_ID, "user", query)
        save_message(SESSION_ID, "assistant", response)

        print("\nBot:", response)


if __name__ == "__main__":
    main()
