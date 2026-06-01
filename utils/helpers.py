"""
Helper utilities for ARIA
"""
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional
import json
import hashlib


def timestamp() -> str:
    """Get current ISO timestamp."""
    return datetime.now().isoformat()


def get_month_identifier(date: datetime = None) -> str:
    """
    Get month identifier for episodic memory (YYYY-MM).

    Args:
        date: Date to get month for (defaults to now)

    Returns:
        Month identifier like "2026-05"
    """
    if date is None:
        date = datetime.now()
    return date.strftime("%Y-%m")


def parse_month_identifier(month_id: str) -> datetime:
    """
    Parse month identifier to datetime.

    Args:
        month_id: Month identifier like "2026-05"

    Returns:
        Datetime for first day of month
    """
    return datetime.strptime(month_id, "%Y-%m")


def get_week_number() -> int:
    """Get current ISO week number."""
    return datetime.now().isocalendar()[1]


def is_same_day(date1: datetime, date2: datetime) -> bool:
    """Check if two dates are the same day."""
    return date1.date() == date2.date()


def days_since(date: datetime) -> int:
    """
    Get days since a given date.

    Args:
        date: Date to calculate from

    Returns:
        Number of days elapsed
    """
    return (datetime.now() - date).days


def sanitize_filename(name: str) -> str:
    """
    Sanitize string to valid filename.

    Args:
        name: Input string

    Returns:
        Safe filename
    """
    import re
    # Remove/replace invalid characters
    safe_name = re.sub(r'[<>:"/\\|?*]', '', name)
    safe_name = safe_name.replace(" ", "_")
    safe_name = safe_name[:255]  # Max filename length
    return safe_name if safe_name else "untitled"


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Truncate text to maximum length.

    Args:
        text: Text to truncate
        max_length: Maximum length (excluding suffix)
        suffix: Suffix for truncated text

    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def calculate_hash(text: str) -> str:
    """
    Calculate hash of text (for deduplication).

    Args:
        text: Text to hash

    Returns:
        SHA256 hex digest
    """
    return hashlib.sha256(text.encode()).hexdigest()


def merge_dicts(dict1: Dict, dict2: Dict) -> Dict:
    """
    Deep merge two dictionaries.
    dict2 values override dict1.

    Args:
        dict1: Base dictionary
        dict2: Dictionary to merge in

    Returns:
        Merged dictionary
    """
    result = dict1.copy()
    for key, value in dict2.items():
        if isinstance(value, dict) and key in result and isinstance(result[key], dict):
            result[key] = merge_dicts(result[key], value)
        else:
            result[key] = value
    return result


def flatten_dict(d: Dict, parent_key: str = "", sep: str = ".") -> Dict:
    """
    Flatten nested dictionary.

    Args:
        d: Dictionary to flatten
        parent_key: Parent key prefix
        sep: Separator for nested keys

    Returns:
        Flattened dictionary
    """
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def get_file_size_mb(path: Path) -> float:
    """
    Get file size in megabytes.

    Args:
        path: File path

    Returns:
        Size in MB
    """
    if path.exists():
        return path.stat().st_size / (1024 * 1024)
    return 0.0


def should_compress_file(path: Path, threshold_lines: int = 500) -> bool:
    """
    Determine if file should be compressed based on line count.

    Args:
        path: File path
        threshold_lines: Line count threshold

    Returns:
        True if should compress
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = sum(1 for _ in f)
        return lines > threshold_lines
    except:
        return False


def format_bytes(bytes_value: int) -> str:
    """
    Format bytes to human-readable string.

    Args:
        bytes_value: Number of bytes

    Returns:
        Formatted string (e.g., "1.5 GB")
    """
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if bytes_value < 1024:
            return f"{bytes_value:.2f} {unit}"
        bytes_value /= 1024
    return f"{bytes_value:.2f} PB"


def format_duration(seconds: float) -> str:
    """
    Format seconds to human-readable duration.

    Args:
        seconds: Number of seconds

    Returns:
        Formatted string (e.g., "2h 30m")
    """
    if seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.1f}m"
    else:
        hours = seconds / 3600
        minutes = (seconds % 3600) / 60
        return f"{int(hours)}h {int(minutes)}m"


__all__ = [
    "timestamp",
    "get_month_identifier",
    "parse_month_identifier",
    "get_week_number",
    "is_same_day",
    "days_since",
    "sanitize_filename",
    "truncate_text",
    "calculate_hash",
    "merge_dicts",
    "flatten_dict",
    "get_file_size_mb",
    "should_compress_file",
    "format_bytes",
    "format_duration",
]
