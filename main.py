import logging

from services.search_service import search_documents
from services.openai_service import ask_ai
from services.cosmos_service import get_history, save_message
from services.prompts import get_prompt
from config import setup_logging

SESSION_ID: str = "session-123"
logger = logging.getLogger(__name__)


def main() -> None:
    """Run the CV chatbot CLI loop with search, AI, and memory."""
    setup_logging()
    logger.info("Starting CV Chatbot")
    print("CV Chatbot with memory")

    while True:
        query = input("Ask: ")
        logger.info("User query: %s", query)

        history = get_history(SESSION_ID)
        docs = search_documents(query)

        if isinstance(docs, str):
            logger.error("Search error: %s", docs)
            print("\nSearch error:", docs)
            continue

        if not docs:
            logger.info("No CV context found for query")
            print("\nNo CV context found for that query.")
            continue

        context = "\n".join(docs)
        prompt = get_prompt(query, history, context)
        response = ask_ai(prompt)

        save_message(SESSION_ID, "user", query)
        save_message(SESSION_ID, "assistant", response)

        print("\nBot:", response)
        logger.info("Response sent to user")


if __name__ == "__main__":
    main()
