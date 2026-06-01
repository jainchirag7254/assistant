"""
Web Search Tool - DuckDuckGo search (completely free)
"""
from typing import List, Dict, Optional
from utils.logger import get_logger, log_agent_action
from permissions.registry import check_permission, ask_permission

logger = get_logger("aria.tools")


async def search(query: str, num_results: int = 5) -> List[Dict]:
    """
    Search web using DuckDuckGo.

    Args:
        query: Search query
        num_results: Number of results

    Returns:
        List of search results
    """
    if not check_permission("web_search", "search"):
        if not ask_permission("web_search", "search", f"Search for: {query}"):
            return []

    try:
        logger.info(f"Web search: {query}")
        log_agent_action("web_search", "search", query)

        # In full implementation, would use DuckDuckGo API
        # For now, return placeholder
        return [
            {
                "title": f"Result {i+1}",
                "url": f"https://example.com/result{i+1}",
                "snippet": f"Information about {query}",
            }
            for i in range(num_results)
        ]

    except Exception as e:
        logger.error(f"Error searching: {e}")
        return []


async def search_news(query: str) -> List[Dict]:
    """Search news."""
    try:
        logger.info(f"News search: {query}")
        return await search(query)
    except Exception as e:
        logger.error(f"Error in news search: {e}")
        return []


async def search_images(query: str) -> List[Dict]:
    """Search images."""
    try:
        logger.info(f"Image search: {query}")
        return await search(query)
    except Exception as e:
        logger.error(f"Error in image search: {e}")
        return []


__all__ = ["search", "search_news", "search_images"]
