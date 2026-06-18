import logging

from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
from config import (
    AZURE_SEARCH_ENDPOINT,
    AZURE_SEARCH_KEY,
    AZURE_SEARCH_INDEX,
)
from utils.exceptions import ConfigurationError, SearchError

logger = logging.getLogger(__name__)


def search_documents(query: str) -> list[str] | str:
    """Search Azure AI Search index for CV content matching the query."""
    logger.info("Searching for: %s", query)
    missing = [
        name
        for name, value in [
            ("AZURE_SEARCH_ENDPOINT", AZURE_SEARCH_ENDPOINT),
            ("AZURE_SEARCH_KEY", AZURE_SEARCH_KEY),
            ("AZURE_SEARCH_INDEX", AZURE_SEARCH_INDEX),
        ]
        if not value
    ]
    if missing:
        raise ConfigurationError(f"Missing required configuration: {', '.join(missing)}")

    try:
        client = SearchClient(
            endpoint=AZURE_SEARCH_ENDPOINT,
            index_name=AZURE_SEARCH_INDEX,
            credential=AzureKeyCredential(AZURE_SEARCH_KEY),
        )

        results = client.search(search_text=query, top=8)
        docs = []
        for r in results:
            section = r.get("section", "Unknown section")
            docs.append(f"{section}: {r['text']}")

        logger.info("Found %d documents for query", len(docs))
        return docs

    except Exception as e:
        logger.error("Search failed: %s", e)
        raise SearchError(f"Search query failed: {e}") from e
