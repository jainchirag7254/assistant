"""
Teaching Agent - Explain concepts and help learning
"""
from typing import Dict, Optional
from utils.logger import get_logger, log_agent_action
from memory_engine.reader import read_memory

logger = get_logger("aria.agents")


async def explain_concept(concept: str, level: str = "beginner") -> str:
    """
    Explain a concept at appropriate level.

    Args:
        concept: What to explain
        level: Difficulty level (beginner, intermediate, advanced)

    Returns:
        Explanation
    """
    try:
        log_agent_action("teaching_agent", "explain", concept)
        # Get user's learning style from memory
        learning_style = read_memory("behavioral", "learning_style.md")
        return f"Explaining '{concept}' at {level} level using {learning_style or 'clear'} approach"
    except Exception as e:
        logger.error(f"Teaching error: {e}")
        return "Error explaining concept"


async def provide_example(concept: str, context: str = None) -> str:
    """
    Provide concrete examples for learning.

    Args:
        concept: What to give examples of
        context: Additional context

    Returns:
        Examples with explanation
    """
    try:
        log_agent_action("teaching_agent", "provide_example", concept)
        return f"Example for '{concept}': [concrete example]"
    except Exception as e:
        logger.error(f"Example error: {e}")
        return "Error providing example"


async def teach_step_by_step(topic: str, steps: int = 5) -> str:
    """
    Break down topic into step-by-step learning.

    Args:
        topic: What to teach
        steps: Number of steps

    Returns:
        Step-by-step guide
    """
    try:
        log_agent_action("teaching_agent", "teach_step_by_step", topic)
        guide = f"Learning '{topic}' in {steps} steps:\n"
        for i in range(1, steps + 1):
            guide += f"{i}. Step {i}\n"
        return guide
    except Exception as e:
        logger.error(f"Teaching error: {e}")
        return "Error creating guide"


async def check_understanding(topic: str) -> str:
    """
    Check if user understands a topic.

    Args:
        topic: What to assess

    Returns:
        Assessment question or feedback
    """
    try:
        log_agent_action("teaching_agent", "check_understanding", topic)
        return f"To check understanding of '{topic}': Can you explain...?"
    except Exception as e:
        logger.error(f"Understanding check error: {e}")
        return "Error checking understanding"


__all__ = [
    "explain_concept",
    "provide_example",
    "teach_step_by_step",
    "check_understanding",
]
