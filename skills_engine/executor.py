"""
Skill Executor - Execute skills
"""
from typing import Optional, Dict, Any
from utils.logger import get_logger, log_agent_action
from .loader import load_skill
from .creator import detect_missing_skill, create_skill

logger = get_logger("aria.skills")


def execute_skill(skill_name: str, context: str = "", memory: Dict = None) -> Optional[str]:
    """
    Execute a specific skill.

    Args:
        skill_name: Skill to execute
        context: Current task context
        memory: User memory context

    Returns:
        Result of skill execution
    """
    try:
        skill = load_skill(skill_name)
        if not skill:
            logger.error(f"Skill not found: {skill_name}")
            return None

        # For now, just log execution
        # In full implementation, would use Claude to execute skill logic
        log_agent_action("skill_executor", f"execute_{skill_name}", "skill_executed")

        return f"Executed skill: {skill_name}"

    except Exception as e:
        logger.error(f"Error executing skill: {e}")
        return None


def execute_with_fallback(task_description: str, context: str = "", memory: Dict = None) -> Optional[str]:
    """
    Try to execute task with appropriate skill, create if needed.

    Args:
        task_description: What user wants
        context: Task context
        memory: User memory

    Returns:
        Result or None if failed
    """
    try:
        # Check if missing skill needed
        if detect_missing_skill(task_description):
            skill_name = create_skill(task_description)
            if skill_name:
                return execute_skill(skill_name, context, memory)

        return None

    except Exception as e:
        logger.error(f"Error executing with fallback: {e}")
        return None


def track_skill_performance(skill_name: str, success: bool, feedback: str = "") -> bool:
    """Track skill effectiveness."""
    try:
        log_agent_action(
            "skill_executor",
            f"track_{skill_name}",
            "success" if success else "failed",
            metadata={"feedback": feedback},
        )
        return True

    except Exception as e:
        logger.error(f"Error tracking skill performance: {e}")
        return False


__all__ = [
    "execute_skill",
    "execute_with_fallback",
    "track_skill_performance",
]
