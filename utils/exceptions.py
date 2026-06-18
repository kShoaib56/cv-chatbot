"""Custom exception classes for the CV chatbot."""


class CVChatbotError(Exception):
    """Base exception for all CV chatbot errors."""


class ConfigurationError(CVChatbotError):
    """Raised when required configuration is missing."""


class SearchError(CVChatbotError):
    """Raised when Azure AI Search fails."""


class CosmosError(CVChatbotError):
    """Raised when Cosmos DB operations fail."""


class OpenAIError(CVChatbotError):
    """Raised when Azure OpenAI calls fail."""
