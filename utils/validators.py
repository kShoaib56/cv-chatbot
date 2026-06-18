"""Input validation utilities."""
from __future__ import annotations


def validate_non_empty(value: str, name: str = "value") -> str:
    """Validate that a string is not empty or whitespace-only."""
    if not value or not value.strip():
        raise ValueError(f"{name} must not be empty")
    return value.strip()


def validate_session_id(session_id: str) -> str:
    """Validate session ID format."""
    if not session_id or len(session_id) < 3:
        raise ValueError("Session ID must be at least 3 characters")
    return session_id.strip()
