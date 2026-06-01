"""
Skill Loader - Load SKILL.md files
"""
from pathlib import Path
from typing import Dict, Optional, List
import json
from config.settings import settings
from utils.logger import get_logger

logger = get_logger("aria.skills")


def load_skill(skill_name: str) -> Optional[Dict]:
    """
    Load a skill by name.

    Args:
        skill_name: Skill name (e.g., "coding", "teaching")

    Returns:
        Skill dict with metadata and content, or None if not found
    """
    try:
        skills_path = settings.memory_path.parent / "skills"
        skill_file = skills_path / skill_name / "SKILL.md"

        if not skill_file.exists():
            logger.warning(f"Skill not found: {skill_name}")
            return None

        with open(skill_file, "r", encoding="utf-8") as f:
            content = f.read()

        return {
            "name": skill_name,
            "content": content,
            "path": str(skill_file),
            "loaded_at": __import__("datetime").datetime.now().isoformat(),
        }

    except Exception as e:
        logger.error(f"Error loading skill {skill_name}: {e}")
        return None


def load_all_skills() -> Dict[str, Dict]:
    """
    Load all available skills.

    Returns:
        Dictionary of skill_name -> skill data
    """
    try:
        skills_path = settings.memory_path.parent / "skills"
        if not skills_path.exists():
            return {}

        skills = {}
        for skill_dir in skills_path.iterdir():
            if skill_dir.is_dir() and (skill_dir / "SKILL.md").exists():
                skill = load_skill(skill_dir.name)
                if skill:
                    skills[skill_dir.name] = skill

        logger.info(f"Loaded {len(skills)} skills")
        return skills

    except Exception as e:
        logger.error(f"Error loading all skills: {e}")
        return {}


def skill_exists(skill_name: str) -> bool:
    """Check if skill exists."""
    skills_path = settings.memory_path.parent / "skills"
    return (skills_path / skill_name / "SKILL.md").exists()


def get_skill_tools(skill_name: str) -> List[str]:
    """
    Get tools required by a skill.

    Args:
        skill_name: Skill name

    Returns:
        List of tool names
    """
    try:
        skill = load_skill(skill_name)
        if not skill:
            return []

        content = skill["content"].lower()

        # Simple parsing: look for "## Tools Required" section
        if "## tools required" in content or "## tools" in content:
            # Extract tools list (simplified)
            tools = []
            lines = content.split("\n")
            in_tools_section = False
            for line in lines:
                if "## tools" in line.lower():
                    in_tools_section = True
                elif in_tools_section and line.startswith("##"):
                    break
                elif in_tools_section and line.startswith("-"):
                    tool = line[2:].strip().lower()
                    if tool:
                        tools.append(tool)

            return tools

        return []

    except Exception as e:
        logger.error(f"Error getting skill tools: {e}")
        return []


__all__ = [
    "load_skill",
    "load_all_skills",
    "skill_exists",
    "get_skill_tools",
]
