"""
Skill Registry - Track and discover skills
"""
from pathlib import Path
from typing import List, Dict, Optional
from config.settings import settings
from utils.logger import get_logger

logger = get_logger("aria.skills")


def get_registry_file() -> Path:
    """Get path to skills registry file."""
    skills_path = settings.memory_path.parent / "skills"
    skills_path.mkdir(parents=True, exist_ok=True)
    return skills_path / "registry.md"


def register_skill(name: str, description: str, tools: List[str] = None, skill_type: str = "general") -> bool:
    """
    Register a skill in the registry.

    Args:
        name: Skill name
        description: What the skill does
        tools: Tools required
        skill_type: Type of skill

    Returns:
        True if successful
    """
    try:
        registry_file = get_registry_file()

        # Create if doesn't exist
        if not registry_file.exists():
            with open(registry_file, "w", encoding="utf-8") as f:
                f.write("# Skills Registry\n\n")

        entry = f"\n## {name}\n- **Description**: {description}\n- **Type**: {skill_type}\n"
        if tools:
            entry += f"- **Tools**: {', '.join(tools)}\n"

        with open(registry_file, "a", encoding="utf-8") as f:
            f.write(entry)

        logger.info(f"Registered skill: {name}")
        return True

    except Exception as e:
        logger.error(f"Error registering skill: {e}")
        return False


def list_skills() -> List[Dict]:
    """
    List all skills from registry.

    Returns:
        List of skill dicts
    """
    try:
        registry_file = get_registry_file()
        if not registry_file.exists():
            return []

        with open(registry_file, "r", encoding="utf-8") as f:
            content = f.read()

        skills = []
        current_skill = None

        for line in content.split("\n"):
            if line.startswith("## "):
                current_skill = {"name": line[3:].strip()}
                skills.append(current_skill)
            elif current_skill and "- **Description**:" in line:
                current_skill["description"] = line.split("- **Description**:")[1].strip()

        return skills

    except Exception as e:
        logger.error(f"Error listing skills: {e}")
        return []


def find_best_skill(task_description: str) -> Optional[str]:
    """
    Find best matching skill for a task.

    Args:
        task_description: What the user wants to do

    Returns:
        Skill name or None if not found
    """
    try:
        skills = list_skills()
        if not skills:
            return None

        # Simple keyword matching
        task_words = set(task_description.lower().split())

        best_match = None
        best_score = 0

        for skill in skills:
            skill_words = set(skill.get("description", "").lower().split())
            score = len(task_words & skill_words)

            if score > best_score:
                best_score = score
                best_match = skill.get("name")

        return best_match if best_score > 0 else None

    except Exception as e:
        logger.error(f"Error finding best skill: {e}")
        return None


def unregister_skill(name: str) -> bool:
    """Remove skill from registry."""
    try:
        registry_file = get_registry_file()
        if not registry_file.exists():
            return False

        with open(registry_file, "r", encoding="utf-8") as f:
            lines = f.readlines()

        new_lines = []
        skip = False
        for line in lines:
            if line.startswith(f"## {name}"):
                skip = True
            elif skip and line.startswith("## "):
                skip = False

            if not skip:
                new_lines.append(line)

        with open(registry_file, "w", encoding="utf-8") as f:
            f.writelines(new_lines)

        return True

    except Exception as e:
        logger.error(f"Error unregistering skill: {e}")
        return False


__all__ = [
    "register_skill",
    "unregister_skill",
    "list_skills",
    "find_best_skill",
]
