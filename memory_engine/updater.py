"""
Memory Updater - Smart memory updates and compression
"""
from pathlib import Path
from datetime import datetime, timedelta
from config.settings import settings
from utils.logger import get_logger, log_memory_operation
from utils.helpers import should_compress_file, get_month_identifier
from .reader import read_memory, list_memory_files
from .writer import write_memory, append_memory

logger = get_logger("aria.memory")


def compress_memory_file(memory_type: str, file: str) -> bool:
    """
    Compress old memory file by archiving old entries.

    Args:
        memory_type: Type of memory
        file: Filename to compress

    Returns:
        True if successful
    """
    try:
        memory_path = settings.memory_path
        memory_file = memory_path / memory_type / file
        
        if not memory_file.exists():
            return False
        
        # Read current content
        with open(memory_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        if len(lines) < settings.compression_threshold:
            return False
        
        # Keep only recent entries (arbitrary: last 200 lines)
        keep_lines = lines[-200:] if len(lines) > 200 else lines
        
        # Create archive
        archive_name = f"{file[:-3]}_archive_{datetime.now().strftime('%Y%m%d')}.md"
        archive_dir = memory_path / memory_type / "archive"
        archive_dir.mkdir(parents=True, exist_ok=True)
        
        # Save old content to archive
        archive_file = archive_dir / archive_name
        with open(archive_file, "w", encoding="utf-8") as f:
            f.writelines(lines)
        
        # Write compressed content back
        with open(memory_file, "w", encoding="utf-8") as f:
            f.writelines(keep_lines)
        
        log_memory_operation("compress", memory_type, file, {
            "original_lines": len(lines),
            "compressed_lines": len(keep_lines),
            "archived_to": archive_name
        })
        
        logger.info(f"Compressed {memory_type}/{file}: {len(lines)} -> {len(keep_lines)} lines")
        return True
    
    except Exception as e:
        logger.error(f"Error compressing memory: {e}")
        return False


def compress_all_memory() -> Dict[str, bool]:
    """
    Compress all memory files that exceed threshold.

    Returns:
        Dictionary of file -> compression success
    """
    try:
        memory_path = settings.memory_path
        results = {}
        
        files_list = list_memory_files()
        
        for mem_type, files in files_list.items():
            for file in files:
                file_path = memory_path / mem_type / file
                if should_compress_file(file_path, settings.compression_threshold):
                    results[f"{mem_type}/{file}"] = compress_memory_file(mem_type, file)
        
        if results:
            logger.info(f"Compressed {len([v for v in results.values() if v])} memory files")
        
        return results
    
    except Exception as e:
        logger.error(f"Error compressing all memory: {e}")
        return {}


def update_after_conversation(conversation_summary: str, agents_used: list = None) -> bool:
    """
    Update relevant memory after a conversation.

    Args:
        conversation_summary: Summary of what was discussed
        agents_used: List of agent names that participated

    Returns:
        True if successful
    """
    try:
        # Add to episodic memory
        entry = f"""
## Conversation
- Time: {datetime.now().isoformat()}
- Summary: {conversation_summary[:500]}
- Agents: {", ".join(agents_used) if agents_used else "general"}
"""
        append_memory("episodic", f"{get_month_identifier()}.md", entry)
        
        log_memory_operation("update", "episodic", "conversation", {
            "summary_length": len(conversation_summary),
            "agents": len(agents_used) if agents_used else 0
        })
        
        return True
    
    except Exception as e:
        logger.error(f"Error updating conversation memory: {e}")
        return False


def update_emotional_state(emotion: str, trigger: str = None, intensity: int = 5) -> bool:
    """
    Update emotional state memory.

    Args:
        emotion: Current emotion (happy, sad, stressed, neutral, etc.)
        trigger: What triggered this emotion
        intensity: Intensity 1-10

    Returns:
        True if successful
    """
    try:
        entry = f"- [{datetime.now().isoformat()}] {emotion} (intensity: {intensity}/10)"
        if trigger:
            entry += f" - Trigger: {trigger}"
        
        append_memory("emotional", "patterns.md", entry)
        log_memory_operation("update", "emotional", "patterns.md")
        
        return True
    
    except Exception as e:
        logger.error(f"Error updating emotional state: {e}")
        return False


def update_goal(goal_name: str, status: str, progress: int = 0) -> bool:
    """
    Update goal progress.

    Args:
        goal_name: Name of goal
        status: "in_progress", "completed", "paused"
        progress: Percentage complete (0-100)

    Returns:
        True if successful
    """
    try:
        entry = f"- [{datetime.now().isoformat()}] {goal_name}: {status} ({progress}%)"
        append_memory("core", "goals.md", entry)
        log_memory_operation("update", "core", "goals.md")
        
        return True
    
    except Exception as e:
        logger.error(f"Error updating goal: {e}")
        return False


def cleanup_old_memory(days_threshold: int = 365) -> int:
    """
    Remove very old episodic memory entries (optional archival).

    Args:
        days_threshold: Delete episodic entries older than this many days

    Returns:
        Number of files archived
    """
    try:
        memory_path = settings.memory_path
        episodic_path = memory_path / "episodic"
        count = 0
        
        if episodic_path.exists():
            threshold_date = datetime.now() - timedelta(days=days_threshold)
            
            for file in episodic_path.glob("*.md"):
                if file.name.startswith("archive"):
                    continue
                
                # Parse date from filename (YYYY-MM.md)
                try:
                    file_date = datetime.strptime(file.stem, "%Y-%m")
                    if file_date < threshold_date:
                        # Archive it
                        archive_dir = episodic_path / "archive"
                        archive_dir.mkdir(exist_ok=True)
                        file.rename(archive_dir / file.name)
                        count += 1
                except ValueError:
                    pass
        
        if count > 0:
            logger.info(f"Archived {count} old memory files")
            log_memory_operation("cleanup", "episodic", metadata={"archived_count": count})
        
        return count
    
    except Exception as e:
        logger.error(f"Error cleaning up old memory: {e}")
        return 0


def merge_memory_contexts(*memory_types: str) -> str:
    """
    Merge multiple memory contexts into one.

    Args:
        *memory_types: Memory types to merge (e.g., "core", "episodic")

    Returns:
        Combined memory content
    """
    try:
        result = []
        for mem_type in memory_types:
            content = read_memory(mem_type)
            if content:
                result.append(f"## {mem_type.upper()}\n{content}")
        
        return "\n---\n".join(result)
    
    except Exception as e:
        logger.error(f"Error merging memory contexts: {e}")
        return ""


from typing import Dict

__all__ = [
    "compress_memory_file",
    "compress_all_memory",
    "update_after_conversation",
    "update_emotional_state",
    "update_goal",
    "cleanup_old_memory",
    "merge_memory_contexts",
]
