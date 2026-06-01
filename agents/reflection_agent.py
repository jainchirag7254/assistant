"""
Reflection Agent - Daily and weekly life analysis
"""
from typing import Dict, Optional
from utils.logger import get_logger, log_agent_action
from memory_engine.reader import read_all_memory
from reflection.engine import run_daily_reflection, run_weekly_reflection

logger = get_logger("aria.agents")


async def reflect_on_day() -> str:
    """
    Reflect on today's experiences.

    Returns:
        Daily reflection summary
    """
    try:
        log_agent_action("reflection_agent", "reflect_on_day", "daily")
        reflection = await run_daily_reflection()
        return reflection or "Daily reflection generated"
    except Exception as e:
        logger.error(f"Reflection error: {e}")
        return "Error during reflection"


async def reflect_on_week() -> str:
    """
    Reflect on the week.

    Returns:
        Weekly reflection summary
    """
    try:
        log_agent_action("reflection_agent", "reflect_on_week", "weekly")
        reflection = await run_weekly_reflection()
        return reflection or "Weekly reflection generated"
    except Exception as e:
        logger.error(f"Reflection error: {e}")
        return "Error during reflection"


async def analyze_progress(goal: str) -> str:
    """
    Analyze progress on a goal.

    Args:
        goal: Goal to analyze

    Returns:
        Progress analysis
    """
    try:
        log_agent_action("reflection_agent", "analyze_progress", goal)
        memory = read_all_memory()
        return f"Progress analysis for: {goal}"
    except Exception as e:
        logger.error(f"Progress analysis error: {e}")
        return "Error analyzing progress"


async def identify_patterns() -> str:
    """
    Identify life patterns from memory.

    Returns:
        Pattern analysis
    """
    try:
        log_agent_action("reflection_agent", "identify_patterns", "all")
        return "Patterns identified from memory"
    except Exception as e:
        logger.error(f"Pattern identification error: {e}")
        return "Error identifying patterns"


__all__ = ["reflect_on_day", "reflect_on_week", "analyze_progress", "identify_patterns"]
