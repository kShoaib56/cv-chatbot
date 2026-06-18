from services.search_service import search_documents
from services.openai_service import ask_ai
from services.cosmos_service import get_history, save_message
from services.prompts import get_prompt

SESSION_ID: str = "session-123"


def main() -> None:
    """Run the CV chatbot CLI loop with search, AI, and memory."""
    print("CV Chatbot with memory")

    while True:
        query = input("Ask: ")

        history = get_history(SESSION_ID)

        docs = search_documents(query)

        if isinstance(docs, str):
            print("\nSearch error:", docs)
            continue

        if not docs:
            print("\nNo CV context found for that query.")
            continue

        context = "\n".join(docs)
        prompt = get_prompt(query, history, context)
        response = ask_ai(prompt)

        save_message(SESSION_ID, "user", query)
        save_message(SESSION_ID, "assistant", response)

        print("\nBot:", response)


if __name__ == "__main__":
    main()
