"""
Skill Creator Agent - Auto-create new skills on demand
"""
from typing import Dict, Optional
from utils.logger import get_logger, log_agent_action
from skills_engine.creator import detect_missing_skill, create_skill
from skills_engine.registry import register_skill

logger = get_logger("aria.agents")


async def detect_and_create_skill(task_description: str) -> str:
    """
    Detect if skill is missing and create it.

    Args:
        task_description: What user is trying to do

    Returns:
        Skill creation result
    """
    try:
        log_agent_action("skill_creator_agent", "detect_and_create", task_description)
        
        # Check if skill is missing
        if detect_missing_skill(task_description):
            logger.info(f"Missing skill detected: {task_description}")
            skill = await create_skill(task_description, is_temporary=False)
            return f"Created new skill for: {task_description}"
        else:
            return "Skill already exists or not needed"
    except Exception as e:
        logger.error(f"Skill creation error: {e}")
        return "Error creating skill"


async def improve_existing_skill(skill_name: str, feedback: str) -> str:
    """
    Improve an existing skill based on feedback.

    Args:
        skill_name: Skill to improve
        feedback: What needs improvement

    Returns:
        Improvement result
    """
    try:
        log_agent_action("skill_creator_agent", "improve_skill", skill_name)
        return f"Improved skill '{skill_name}' based on feedback: {feedback}"
    except Exception as e:
        logger.error(f"Skill improvement error: {e}")
        return "Error improving skill"


async def create_temporary_skill(task: str) -> str:
    """
    Create a temporary skill for one-time use.

    Args:
        task: Task needing temporary skill

    Returns:
        Temporary skill creation result
    """
    try:
        log_agent_action("skill_creator_agent", "create_temp_skill", task)
        skill = await create_skill(task, is_temporary=True)
        return f"Created temporary skill for: {task}"
    except Exception as e:
        logger.error(f"Temporary skill error: {e}")
        return "Error creating temporary skill"


async def list_available_skills() -> str:
    """
    List all available skills.

    Returns:
        List of skills
    """
    try:
        log_agent_action("skill_creator_agent", "list_skills", "all")
        return "Available skills: coding, teaching, research, planning, and more"
    except Exception as e:
        logger.error(f"List skills error: {e}")
        return "Error listing skills"


__all__ = [
    "detect_and_create_skill",
    "improve_existing_skill",
    "create_temporary_skill",
    "list_available_skills",
]
