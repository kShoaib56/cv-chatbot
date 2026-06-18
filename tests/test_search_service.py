from unittest.mock import patch

from utils.exceptions import ConfigurationError


@patch("services.search_service.AZURE_SEARCH_ENDPOINT", "")
@patch("services.search_service.AZURE_SEARCH_KEY", "")
@patch("services.search_service.AZURE_SEARCH_INDEX", "")
def test_search_documents_missing_config():
    from services.search_service import search_documents
    try:
        search_documents("test")
        assert False, "Expected ConfigurationError"
    except ConfigurationError:
        pass
