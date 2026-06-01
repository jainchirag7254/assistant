"""
Memory Agent - Handles memory operations
"""
from typing import Dict, Optional
from memory_engine.reader import read_memory, get_relevant_memory
from memory_engine.writer import write_memory, append_memory
from utils.logger import get_logger, log_agent_action

logger = get_logger("aria.agents")


async def handle_memory_request(request: str, action: str = "read") -> str:
    """
    Handle memory operations.

    Args:
        request: What memory to access
        action: read, write, update

    Returns:
        Memory content or confirmation
    """
    try:
        if action == "read":
            memory = get_relevant_memory(request)
            log_agent_action("memory_agent", "read", request)
            return memory if memory else "No relevant memory found"

        elif action == "write":
            success = append_memory("episodic", "current.md", request)
            log_agent_action("memory_agent", "write", "episodic")
            return "Memory updated" if success else "Failed to update memory"

        else:
            return "Unknown memory action"

    except Exception as e:
        logger.error(f"Memory agent error: {e}")
        return f"Error: {e}"


__all__ = ["handle_memory_request"]
