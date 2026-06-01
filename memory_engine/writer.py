"""
Memory Writer - Write and update memory files
"""
from pathlib import Path
from typing import Optional, Dict, Any
from datetime import datetime
from config.settings import settings
from utils.logger import get_logger, log_memory_operation
from utils.helpers import get_month_identifier, timestamp

logger = get_logger("aria.memory")


def write_memory(memory_type: str, file: str, content: str, append: bool = False) -> bool:
    """
    Write or update memory file.

    Args:
        memory_type: Type of memory (core, episodic, behavioral, emotional, semantic, reflection)
        file: Filename (e.g., "identity.md")
        content: Content to write
        append: If True, append to file instead of overwriting

    Returns:
        True if successful, False otherwise

    Examples:
        write_memory("core", "identity.md", "# Identity\\nName: User")
        write_memory("episodic", "2026-05.md", "- Event", append=True)
    """
    try:
        memory_path = settings.memory_path
        type_path = memory_path / memory_type
        type_path.mkdir(parents=True, exist_ok=True)
        
        memory_file = type_path / file
        
        if append and memory_file.exists():
            with open(memory_file, "a", encoding="utf-8") as f:
                f.write("\n" + content)
        else:
            with open(memory_file, "w", encoding="utf-8") as f:
                f.write(content)
        
        log_memory_operation(
            "write" if not append else "append",
            memory_type,
            file,
            {"size_bytes": len(content)}
        )
        return True
    
    except Exception as e:
        logger.error(f"Error writing memory: {e}")
        log_memory_operation("write_error", memory_type, file, {"error": str(e)})
        return False


def append_memory(memory_type: str, file: str, content: str) -> bool:
    """
    Append to existing memory file.

    Args:
        memory_type: Type of memory
        file: Filename
        content: Content to append

    Returns:
        True if successful
    """
    return write_memory(memory_type, file, content, append=True)


def create_episodic_entry(event: str, emotion: str = "neutral", context: str = "") -> bool:
    """
    Create entry in episodic memory for an event.

    Args:
        event: What happened
        emotion: Emotional response (happy, sad, neutral, stressed, excited, etc.)
        context: Why this matters / context

    Returns:
        True if successful
    """
    try:
        month = get_month_identifier()
        
        # Create entry
        entry = f"""
## {timestamp()}
- **Event**: {event}
- **Emotion**: {emotion}
- **Context**: {context}
"""
        
        return append_memory("episodic", f"{month}.md", entry)
    
    except Exception as e:
        logger.error(f"Error creating episodic entry: {e}")
        return False


def update_behavioral_pattern(pattern_type: str, observation: str, append: bool = True) -> bool:
    """
    Update behavioral pattern memory.

    Args:
        pattern_type: Type of pattern (habit, trigger, learning_style)
        observation: What was observed
        append: Whether to append (True) or overwrite (False)

    Returns:
        True if successful
    """
    try:
        file_map = {
            "habit": "habits.md",
            "trigger": "triggers.md",
            "learning": "learning_style.md",
        }
        
        file = file_map.get(pattern_type, "patterns.md")
        
        entry = f"\n- [{timestamp()}] {observation}"
        
        return write_memory("behavioral", file, entry, append=append)
    
    except Exception as e:
        logger.error(f"Error updating behavioral pattern: {e}")
        return False


def update_reflection(reflection_type: str, content: str) -> bool:
    """
    Update reflection memory (daily or weekly).

    Args:
        reflection_type: "daily" or "weekly"
        content: Reflection content

    Returns:
        True if successful
    """
    try:
        file = f"{reflection_type}.md"
        entry = f"\n## {timestamp()}\n{content}"
        return write_memory("reflection", file, entry, append=True)
    
    except Exception as e:
        logger.error(f"Error updating reflection: {e}")
        return False


def update_memory_typed(memory_type: str, file: str, data: Dict[str, Any]) -> bool:
    """
    Update memory with typed data (dict), formatted nicely.

    Args:
        memory_type: Type of memory
        file: Filename
        data: Dictionary to write

    Returns:
        True if successful
    """
    try:
        # Format as markdown
        lines = []
        for key, value in data.items():
            if isinstance(value, (list, dict)):
                lines.append(f"## {key}")
                lines.append(f"```json")
                import json
                lines.append(json.dumps(value, indent=2))
                lines.append("```")
            else:
                lines.append(f"- **{key}**: {value}")
        
        content = "\n".join(lines)
        return write_memory(memory_type, file, content)
    
    except Exception as e:
        logger.error(f"Error updating typed memory: {e}")
        return False


def delete_memory_file(memory_type: str, file: str) -> bool:
    """
    Delete a memory file (with warning).

    Args:
        memory_type: Type of memory
        file: Filename to delete

    Returns:
        True if successful
    """
    try:
        memory_path = settings.memory_path
        memory_file = memory_path / memory_type / file
        
        if memory_file.exists():
            memory_file.unlink()
            log_memory_operation("delete", memory_type, file)
            return True
        
        return False
    
    except Exception as e:
        logger.error(f"Error deleting memory: {e}")
        return False


__all__ = [
    "write_memory",
    "append_memory",
    "create_episodic_entry",
    "update_behavioral_pattern",
    "update_reflection",
    "update_memory_typed",
    "delete_memory_file",
]
