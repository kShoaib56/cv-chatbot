"""Minimal config: read OpenAI/Azure values from environment.

This file automatically loads a local .env file when present. Put secrets
in environment variables or a .env file that is not committed to source
control.
"""

import logging
import os
from pathlib import Path
from typing import Final


def setup_logging() -> None:
    """Configure application-wide logging."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def _load_local_dotenv(dotenv_path: str = ".env") -> None:
    """Load environment variables from a .env file if it exists."""
    path = Path(dotenv_path)
    if not path.is_file():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_local_dotenv()

AZURE_OPENAI_API_KEY: Final[str] = os.getenv("AZURE_OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") or ""
AZURE_OPENAI_ENDPOINT: Final[str] = os.getenv("AZURE_OPENAI_ENDPOINT", "")
AZURE_OPENAI_DEPLOYMENT: Final[str] = os.getenv("AZURE_OPENAI_DEPLOYMENT", "")
AZURE_OPENAI_API_VERSION: Final[str] = os.getenv("AZURE_OPENAI_API_VERSION", "2023-05-15")

AZURE_SEARCH_ENDPOINT: Final[str] = os.getenv("AZURE_SEARCH_ENDPOINT", "")
AZURE_SEARCH_KEY: Final[str] = os.getenv("AZURE_SEARCH_KEY", "")
AZURE_SEARCH_INDEX: Final[str] = os.getenv("AZURE_SEARCH_INDEX", "")

COSMOS_CONNECTION_STRING: Final[str] = os.getenv("COSMOS_CONNECTION_STRING", "")
COSMOS_DATABASE_NAME: Final[str] = os.getenv("COSMOS_DATABASE_NAME", "")
COSMOS_CONTAINER_NAME: Final[str] = os.getenv("COSMOS_CONTAINER_NAME", "")
