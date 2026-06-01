"""
Memory Reader - Read memory from markdown files
"""
from pathlib import Path
from typing import Optional, Dict, List
from config.settings import settings
from utils.logger import get_logger, log_memory_operation
from utils.helpers import get_month_identifier

logger = get_logger("aria.memory")


def read_memory(memory_type: str, file: str = None) -> str:
    """
    Read specific memory file.

    Args:
        memory_type: Type of memory (core, episodic, behavioral, emotional, semantic, reflection)
        file: Specific file within memory type (optional, e.g., "identity.md")

    Returns:
        Content of memory file or empty string if not found

    Examples:
        read_memory("core", "identity.md")  # Read identity
        read_memory("episodic", "2026-05.md")  # Read May 2026 events
        read_memory("behavioral", "habits.md")  # Read habits
    """
    try:
        memory_path = settings.memory_path
        
        if memory_type == "all":
            # Special case: read all memory
            return read_all_memory()
        
        if memory_type == "relevant":
            # Special case: search for relevant memory
            return get_relevant_memory(file)
        
        # Build path
        if memory_type == "episodic" and not file:
            # Default to current month
            file = f"{get_month_identifier()}.md"
        
        memory_file = memory_path / memory_type / file if file else memory_path / memory_type
        
        if not memory_file.exists():
            logger.debug(f"Memory file not found: {memory_file}")
            log_memory_operation("read_not_found", memory_type, str(file))
            return ""
        
        with open(memory_file, "r", encoding="utf-8") as f:
            content = f.read()
        
        log_memory_operation("read", memory_type, str(file), {"size_bytes": len(content)})
        return content
    
    except Exception as e:
        logger.error(f"Error reading memory: {e}")
        log_memory_operation("read_error", memory_type, str(file), {"error": str(e)})
        return ""


def read_all_memory() -> str:
    """
    Read all memory files and combine into one context.
    
    Returns:
        Combined memory content with type headers
    """
    try:
        memory_path = settings.memory_path
        all_memory = []
        
        memory_types = ["core", "behavioral", "emotional", "semantic", "episodic", "reflection"]
        
        for mem_type in memory_types:
            type_path = memory_path / mem_type
            if type_path.exists():
                all_memory.append(f"## {mem_type.upper()} MEMORY\n")
                
                for file in sorted(type_path.glob("*.md")):
                    content = read_memory(mem_type, file.name)
                    if content:
                        all_memory.append(f"\n### {file.stem}\n{content}\n")
        
        result = "\n".join(all_memory)
        log_memory_operation("read", "all", metadata={"size_bytes": len(result)})
        return result
    
    except Exception as e:
        logger.error(f"Error reading all memory: {e}")
        return ""


def get_relevant_memory(query: str = None) -> str:
    """
    Get memory relevant to a query/task.
    Uses keyword matching to find relevant files.
    
    Args:
        query: What to search for (e.g., "goal planning", "stress triggers")
    
    Returns:
        Combined relevant memory content
    """
    try:
        if not query:
            return ""
        
        relevant_memory = []
        memory_path = settings.memory_path
        query_lower = query.lower()
        
        # Search priority
        priority_files = {
            "goals": memory_path / "core" / "goals.md",
            "psychology": memory_path / "core" / "psychology.md",
            "habits": memory_path / "behavioral" / "habits.md",
            "triggers": memory_path / "behavioral" / "triggers.md",
            "learning": memory_path / "behavioral" / "learning_style.md",
            "emotions": memory_path / "emotional" / "patterns.md",
        }
        
        # Check for keyword matches
        for key, file_path in priority_files.items():
            if key in query_lower and file_path.exists():
                content = read_memory(file_path.parent.name, file_path.name)
                if content:
                    relevant_memory.append(content)
        
        # Search recent episodic memory
        episodic_path = memory_path / "episodic"
        if episodic_path.exists():
            # Get last 3 months
            recent_files = sorted(episodic_path.glob("*.md"))[-3:]
            for file in recent_files:
                content = read_memory("episodic", file.name)
                if content and len(relevant_memory) < 3:  # Limit to avoid context bloat
                    relevant_memory.append(content[:1000])  # Truncate long episodic entries
        
        result = "\n---\n".join(relevant_memory)
        log_memory_operation("read", "relevant", metadata={"query": query, "results": len(relevant_memory)})
        return result
    
    except Exception as e:
        logger.error(f"Error getting relevant memory: {e}")
        return ""


def read_episodic(month: str = None) -> str:
    """
    Read episodic memory for given month.
    
    Args:
        month: Month identifier (e.g., "2026-05" for May 2026).
               Defaults to current month.
    
    Returns:
        Episodic memory content for that month
    """
    if not month:
        month = get_month_identifier()
    
    return read_memory("episodic", f"{month}.md")


def list_memory_files() -> Dict[str, List[str]]:
    """
    List all available memory files by type.
    
    Returns:
        Dictionary of memory type -> list of files
    """
    try:
        memory_path = settings.memory_path
        result = {}
        
        for mem_type in ["core", "episodic", "behavioral", "emotional", "semantic", "reflection"]:
            type_path = memory_path / mem_type
            files = []
            if type_path.exists():
                files = [f.name for f in type_path.glob("*.md")]
            result[mem_type] = sorted(files)
        
        return result
    
    except Exception as e:
        logger.error(f"Error listing memory files: {e}")
        return {}


__all__ = [
    "read_memory",
    "read_all_memory",
    "get_relevant_memory",
    "read_episodic",
    "list_memory_files",
]
