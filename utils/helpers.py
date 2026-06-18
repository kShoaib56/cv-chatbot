"""Utility helper functions."""

def read_text(path: str) -> str:
    """Read and return the contents of a text file."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
