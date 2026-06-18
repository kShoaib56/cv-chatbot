import logging

from azure.cosmos import CosmosClient
from config import (
    COSMOS_CONNECTION_STRING,
    COSMOS_DATABASE_NAME,
    COSMOS_CONTAINER_NAME,
)
from utils.exceptions import CosmosError

logger = logging.getLogger(__name__)

try:
    client = CosmosClient.from_connection_string(COSMOS_CONNECTION_STRING)
    database = client.get_database_client(COSMOS_DATABASE_NAME)
    container = database.get_container_client(COSMOS_CONTAINER_NAME)
    logger.info("Connected to Cosmos DB")
except Exception as e:
    logger.warning("Cosmos initialization warning: %s", e)
    container = None


def get_history(session_id: str) -> list[dict[str, str]]:
    """Retrieve chat history for a given session from Cosmos DB."""
    if not container:
        logger.warning("Cosmos container not available")
        return []
    try:
        item = container.read_item(item=session_id, partition_key=session_id)
        history = item.get("history", [])
        logger.info("Retrieved %d history messages for session %s", len(history), session_id)
        return history
    except Exception as e:
        logger.error("Failed to retrieve history: %s", e)
        raise CosmosError(f"Failed to retrieve history: {e}") from e


def save_message(session_id: str, role: str, content: str) -> None:
    """Save a chat message to Cosmos DB for the given session."""
    if not container:
        logger.warning("Cosmos container not available, skipping save")
        return
    try:
        history = get_history(session_id)
        history.append({"role": role, "content": content})
        container.upsert_item({
            "id": session_id,
            "session_id": session_id,
            "history": history
        })
        logger.info("Saved %s message for session %s", role, session_id)
    except Exception as e:
        logger.error("Failed to save message: %s", e)
        raise CosmosError(f"Failed to save message: {e}") from e
