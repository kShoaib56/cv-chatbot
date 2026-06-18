"""Session ID generation utilities."""
from __future__ import annotations

import uuid


def generate_session_id() -> str:
    """Generate a unique session identifier."""
    return str(uuid.uuid4())


def format_session_id(session_id: str) -> str:
    """Format a session ID for display."""
    return session_id[:8] + "..."
