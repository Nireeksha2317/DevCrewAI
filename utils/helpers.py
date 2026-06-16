"""Shared helper utilities for DevCrew AI."""

from pathlib import Path


def format_agent_output(message: str) -> str:
    """Format text for display in the Streamlit UI."""
    return message.strip()


def save_text_to_file(path: str, content: str) -> None:
    """Save text content to a file, creating parent directories if needed."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content.strip(), encoding="utf-8")


def read_text_from_file(path: Path | str) -> str:
    """Read text content from a file if it exists, otherwise return an empty string."""
    file_path = Path(path)
    return file_path.read_text(encoding="utf-8") if file_path.exists() else ""
