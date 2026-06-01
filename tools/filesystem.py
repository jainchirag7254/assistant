"""
Filesystem Tool - File and directory operations
Cross-platform using pathlib
"""
from pathlib import Path
from typing import Optional, List, Dict
from utils.logger import get_logger, log_agent_action
from permissions.registry import check_permission, ask_permission

logger = get_logger("aria.tools")


def read_file(file_path: str) -> Optional[str]:
    """
    Read file content.

    Args:
        file_path: Path to file

    Returns:
        File content or None
    """
    if not check_permission("filesystem", "read"):
        if not ask_permission("filesystem", "read", f"Read {file_path}"):
            return None

    try:
        path = Path(file_path)
        if not path.exists():
            logger.warning(f"File not found: {file_path}")
            return None

        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        log_agent_action("filesystem", "read", file_path)
        return content

    except Exception as e:
        logger.error(f"Error reading file: {e}")
        return None


def write_file(file_path: str, content: str) -> bool:
    """Write to file."""
    if not check_permission("filesystem", "write"):
        if not ask_permission("filesystem", "write", f"Write to {file_path}"):
            return False

    try:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

        log_agent_action("filesystem", "write", file_path)
        return True

    except Exception as e:
        logger.error(f"Error writing file: {e}")
        return False


def list_directory(dir_path: str) -> List[str]:
    """List directory contents."""
    try:
        path = Path(dir_path)
        if not path.is_dir():
            return []

        return [str(p.name) for p in path.iterdir()]

    except Exception as e:
        logger.error(f"Error listing directory: {e}")
        return []


def create_folder(dir_path: str) -> bool:
    """Create directory."""
    if not check_permission("filesystem", "write"):
        return False

    try:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        return True

    except Exception as e:
        logger.error(f"Error creating folder: {e}")
        return False


def delete_file(file_path: str) -> bool:
    """Delete file (requires confirmation)."""
    if not check_permission("filesystem", "delete"):
        if not ask_permission("filesystem", "delete", f"Delete {file_path}"):
            return False

    try:
        Path(file_path).unlink()
        log_agent_action("filesystem", "delete", file_path)
        return True

    except Exception as e:
        logger.error(f"Error deleting file: {e}")
        return False


__all__ = [
    "read_file",
    "write_file",
    "list_directory",
    "create_folder",
    "delete_file",
]
