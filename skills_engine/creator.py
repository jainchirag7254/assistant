"""
Skill Creator - Auto-generate new skills
"""
from pathlib import Path
from datetime import datetime
from typing import Optional, List
from config.settings import settings
from utils.logger import get_logger
from .registry import register_skill

logger = get_logger("aria.skills")


def detect_missing_skill(task_description: str) -> bool:
    """
    Detect if a skill is needed for a task.

    Args:
        task_description: What user wants to do

    Returns:
        True if new skill needed
    """
    # Simplified: check if it's a complex enough request
    return len(task_description) > 20 and "how" in task_description.lower()


def generate_skill_md(
    name: str,
    description: str,
    instructions: str,
    tools: List[str] = None,
    examples: str = None,
) -> str:
    """
    Generate SKILL.md content.

    Args:
        name: Skill name
        description: What it does
        instructions: How to use it
        tools: Required tools
        examples: Usage examples

    Returns:
        Markdown content
    """
    md = f"""# {name}

## Description
{description}

## When to Use
- When user asks for {name.lower()}
- To help with {name.lower()} tasks

## Step by Step
{instructions}

## Tools Required
"""

    if tools:
        for tool in tools:
            md += f"- {tool}\n"
    else:
        md += "- None required\n"

    md += "\n## Examples\n"

    if examples:
        md += examples
    else:
        md += "Examples will be added as the skill is used.\n"

    md += f"""

## Success Criteria
- Task is completed
- User is satisfied

## Notes
Auto-generated skill - {datetime.now().isoformat()}
"""

    return md


def create_skill(
    task_description: str,
    is_temporary: bool = False,
    skill_name: str = None,
) -> Optional[str]:
    """
    Create a new skill.

    Args:
        task_description: What the skill should do
        is_temporary: If True, create in temporary folder
        skill_name: Custom name for skill (auto-generated if None)

    Returns:
        Skill name or None if failed
    """
    try:
        # Generate skill name from description
        if not skill_name:
            words = task_description.split()[:3]
            skill_name = "_".join(word.lower() for word in words)

        # Sanitize skill name
        skill_name = "".join(c if c.isalnum() or c == "_" else "_" for c in skill_name)

        skills_path = settings.memory_path.parent / "skills"

        if is_temporary:
            skill_path = skills_path / "temporary" / skill_name
        else:
            skill_path = skills_path / skill_name

        skill_path.mkdir(parents=True, exist_ok=True)

        # Generate SKILL.md
        skill_md = generate_skill_md(
            name=skill_name,
            description=f"Helps with: {task_description}",
            instructions="1. Understand the task\n2. Execute steps\n3. Return result\n4. Update memory",
            tools=None,
            examples=None,
        )

        skill_file = skill_path / "SKILL.md"
        with open(skill_file, "w", encoding="utf-8") as f:
            f.write(skill_md)

        # Register if not temporary
        if not is_temporary:
            register_skill(
                name=skill_name,
                description=f"Helps with: {task_description}",
                tools=[],
                skill_type="auto-generated",
            )

        logger.info(f"Created skill: {skill_name}")
        return skill_name

    except Exception as e:
        logger.error(f"Error creating skill: {e}")
        return None


def cleanup_temporary_skills() -> int:
    """Remove expired temporary skills."""
    try:
        skills_path = settings.memory_path.parent / "skills" / "temporary"
        if not skills_path.exists():
            return 0

        count = 0
        for skill_dir in skills_path.iterdir():
            if skill_dir.is_dir():
                # Remove old temporary skills
                skill_dir_rmtree = __import__("shutil").rmtree
                skill_dir_rmtree(skill_dir)
                count += 1

        if count > 0:
            logger.info(f"Cleaned up {count} temporary skills")

        return count

    except Exception as e:
        logger.error(f"Error cleaning up temporary skills: {e}")
        return 0


def test_skill(skill_name: str) -> bool:
    """Validate a skill exists and is loadable."""
    try:
        skills_path = settings.memory_path.parent / "skills"
        skill_file = skills_path / skill_name / "SKILL.md"

        if skill_file.exists():
            with open(skill_file, "r", encoding="utf-8") as f:
                content = f.read()
            return len(content) > 0

        return False

    except Exception as e:
        logger.error(f"Error testing skill: {e}")
        return False


__all__ = [
    "detect_missing_skill",
    "generate_skill_md",
    "create_skill",
    "cleanup_temporary_skills",
    "test_skill",
]
