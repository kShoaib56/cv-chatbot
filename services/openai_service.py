"""Azure OpenAI service wrapper with logging.

Provides a small helper to call Azure OpenAI's chat completions.
"""
from __future__ import annotations

import logging

from openai import AzureOpenAI

from config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION,
)
from utils.exceptions import ConfigurationError, OpenAIError

logger = logging.getLogger(__name__)


def _create_client() -> AzureOpenAI:
    return AzureOpenAI(
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
    )


def ask_ai(question: str) -> str:
    """Send question to the model and return the assistant reply as text."""
    logger.info("Sending question to Azure OpenAI")
    if not AZURE_OPENAI_API_KEY or not AZURE_OPENAI_ENDPOINT or not AZURE_OPENAI_DEPLOYMENT:
        missing = [
            name
            for name, value in [
                ("AZURE_OPENAI_API_KEY", AZURE_OPENAI_API_KEY),
                ("AZURE_OPENAI_ENDPOINT", AZURE_OPENAI_ENDPOINT),
                ("AZURE_OPENAI_DEPLOYMENT", AZURE_OPENAI_DEPLOYMENT),
            ]
            if not value
        ]
        raise ConfigurationError(f"Missing required configuration: {', '.join(missing)}")

    try:
        client = _create_client()
        response = client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": question},
            ],
        )

        result = response.choices[0].message.content
        logger.info("Received response from Azure OpenAI")
        return result
    except Exception as exc:
        logger.error("Azure OpenAI call failed: %s", exc)
        raise OpenAIError(f"Error calling OpenAI: {exc!r}") from exc
