from unittest.mock import patch

import config


def test_setup_logging_does_not_raise():
    config.setup_logging()


def test_load_local_dotenv_no_file():
    config._load_local_dotenv("nonexistent.env")


@patch.dict("os.environ", {}, clear=True)
def test_config_defaults():
    assert config.AZURE_OPENAI_API_KEY == ""
    assert config.AZURE_SEARCH_ENDPOINT == ""
