"""
Research Agent - Web research and information gathering
"""
from typing import Dict, List, Optional
from utils.logger import get_logger, log_agent_action

logger = get_logger("aria.agents")


async def research(query: str) -> str:
    """Research a topic."""
    try:
        log_agent_action("research_agent", "research", query)
        return f"Researching: {query}"
    except Exception as e:
        logger.error(f"Research agent error: {e}")
        return "Error in research"


__all__ = ["research"]
