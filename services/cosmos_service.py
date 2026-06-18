from azure.cosmos import CosmosClient
from config import (
    COSMOS_CONNECTION_STRING,
    COSMOS_DATABASE_NAME,
    COSMOS_CONTAINER_NAME,
)
from utils.exceptions import CosmosError

try:
    client = CosmosClient.from_connection_string(COSMOS_CONNECTION_STRING)
    database = client.get_database_client(COSMOS_DATABASE_NAME)
    container = database.get_container_client(COSMOS_CONTAINER_NAME)
except Exception as e:
    print("Cosmos initialization warning:", e)
    container = None


def get_history(session_id: str) -> list[dict[str, str]]:
    """Retrieve chat history for a given session from Cosmos DB."""
    if not container:
        return []
    try:
        item = container.read_item(item=session_id, partition_key=session_id)
        return item.get("history", [])
    except Exception as e:
        raise CosmosError(f"Failed to retrieve history: {e}") from e


def save_message(session_id: str, role: str, content: str) -> None:
    """Save a chat message to Cosmos DB for the given session."""
    if not container:
        return
    try:
        history = get_history(session_id)

        history.append({
            "role": role,
            "content": content
        })

        container.upsert_item({
            "id": session_id,
            "session_id": session_id,
            "history": history
        })
    except Exception as e:
        raise CosmosError(f"Failed to save message: {e}") from e
