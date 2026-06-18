from unittest.mock import patch

from utils.exceptions import ConfigurationError


@patch("services.openai_service.AZURE_OPENAI_API_KEY", "")
@patch("services.openai_service.AZURE_OPENAI_ENDPOINT", "")
@patch("services.openai_service.AZURE_OPENAI_DEPLOYMENT", "")
def test_ask_ai_missing_config():
    from services.openai_service import ask_ai
    try:
        ask_ai("test question")
        assert False, "Expected ConfigurationError"
    except ConfigurationError:
        pass
