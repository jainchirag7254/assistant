"""
Memory Seeder - Onboarding questionnaire to initialize memory
"""
from datetime import datetime
from memory_engine.writer import write_memory, update_memory_typed
from utils.logger import get_logger

logger = get_logger("aria.memory")


def run_onboarding_questionnaire():
    """
    Run interactive onboarding questionnaire.
    Asks 15 carefully designed questions and seeds initial memory.
    
    Returns:
        Dictionary of answers
    """
    print("\n" + "="*60)
    print("Welcome to ARIA - Your Personal AI Companion")
    print("="*60)
    print("\nI'm ARIA. I'd love to get to know you better.")
    print("Please answer these questions honestly - they'll help me")
    print("understand you and become a better companion.\n")
    
    answers = {}
    
    # Identity Questions
    print("--- GETTING TO KNOW YOU ---\n")
    
    answers['name'] = input("What's your name? ")
    answers['age'] = input("What's your age range? (20s/30s/40s/etc) ")
    answers['occupation'] = input("What do you do (work/education)? ")
    answers['location'] = input("Where are you located? (city/country optional) ")
    
    # Psychology Questions
    print("\n--- YOUR PERSONALITY ---\n")
    
    answers['personality'] = input("How would you describe yourself in 3 words? ")
    answers['strengths'] = input("What are your top 3 strengths? ")
    answers['challenges'] = input("What challenges do you typically face? ")
    answers['values'] = input("What matters most to you in life? ")
    
    # Learning & Communication
    print("\n--- HOW YOU LEARN & COMMUNICATE ---\n")
    
    answers['learning_style'] = input("How do you learn best? (examples/stories/step-by-step/big-picture) ")
    answers['communication'] = input("Preferred communication style? (direct/gentle/formal/casual) ")
    answers['feedback'] = input("How do you prefer feedback? (positive-first/direct/honest) ")
    
    # Goals & Motivation
    print("\n--- YOUR GOALS ---\n")
    
    answers['short_term_goal'] = input("What's a goal for the next 3 months? ")
    answers['long_term_goal'] = input("What's your biggest life goal? ")
    answers['motivation'] = input("What motivates you most? ")
    answers['stress_trigger'] = input("What typically stresses you out? ")
    
    # Voice & Integration
    print("\n--- PREFERENCES ---\n")
    
    answers['voice_preference'] = input("Voice preference? (male_warm/male_professional/female_calm/female_energetic) ")
    answers['enable_voice'] = input("Enable voice mode? (yes/no) ").lower() == 'yes'
    
    # Seed memory files
    seed_identity_memory(answers)
    seed_psychology_memory(answers)
    seed_goals_memory(answers)
    
    print("\n" + "="*60)
    print("Great! I've learned about you. Let's begin our journey together.")
    print("="*60 + "\n")
    
    return answers


def seed_identity_memory(answers: dict):
    """Create initial identity memory."""
    content = f"""# User Identity

## Basic Information
- **Name**: {answers.get('name', 'User')}
- **Age**: {answers.get('age', 'Not specified')}
- **Occupation**: {answers.get('occupation', 'Not specified')}
- **Location**: {answers.get('location', 'Not specified')}

## Personality
- **Self-Description**: {answers.get('personality', '')}
- **Strengths**: {answers.get('strengths', '')}
- **Challenges**: {answers.get('challenges', '')}

## Core Values
{answers.get('values', 'Not specified')}

## Preferences
- **Communication Style**: {answers.get('communication', 'balanced')}
- **Feedback Style**: {answers.get('feedback', 'honest')}
- **Learning Style**: {answers.get('learning_style', 'mixed')}

## Last Updated
{datetime.now().isoformat()}
"""
    write_memory("core", "identity.md", content)
    logger.info("Seeded identity memory")


def seed_psychology_memory(answers: dict):
    """Create initial psychology memory."""
    content = f"""# Psychological Profile

## Personality Traits
{answers.get('personality', '')}

## Strengths
- {answers.get('strengths', 'To be discovered').replace(', ', '\\n- ')}

## Growth Areas
- {answers.get('challenges', 'To be discovered').replace(', ', '\\n- ')}

## Motivation Sources
{answers.get('motivation', 'To be discovered')}

## Stress Triggers
- {answers.get('stress_trigger', 'To be discovered')}

## Communication Preferences
- **Style**: {answers.get('communication', 'balanced')}
- **Feedback**: {answers.get('feedback', 'constructive')}

## Learning Style
- **Preferred Method**: {answers.get('learning_style', 'mixed')}

## Current Emotional Baseline
- Optimism Level: 5/10 (to be refined)
- Stress Level: 5/10 (to be refined)
- Energy Level: 5/10 (to be refined)

## Notes
Creating initial profile. Will be refined through conversations.

## Last Updated
{datetime.now().isoformat()}
"""
    write_memory("core", "psychology.md", content)
    logger.info("Seeded psychology memory")


def seed_goals_memory(answers: dict):
    """Create initial goals memory."""
    content = f"""# Current Goals

## Short-term Goals (3 months)
- {answers.get('short_term_goal', 'To be defined')}

## Long-term Goals
- {answers.get('long_term_goal', 'To be defined')}

## Motivation
{answers.get('motivation', 'To be discovered')}

## Goal Status
All goals created from onboarding. Status: not_started

## Notes
Initial goals from onboarding. Will be refined and tracked.

## Last Updated
{datetime.now().isoformat()}
"""
    write_memory("core", "goals.md", content)
    logger.info("Seeded goals memory")


def create_empty_memory_structure():
    """Create empty memory files if they don't exist."""
    try:
        # Core memory
        write_memory("core", "identity.md", "# User Identity\n\n(To be populated during onboarding)")
        write_memory("core", "psychology.md", "# Psychology Profile\n\n(To be populated during onboarding)")
        write_memory("core", "relationships.md", "# Important People\n\n(To be updated as conversations happen)")
        write_memory("core", "goals.md", "# Goals\n\n(To be populated during onboarding)")
        
        # Behavioral memory
        write_memory("behavioral", "habits.md", "# Habits\n\n(To be discovered)")
        write_memory("behavioral", "triggers.md", "# Triggers\n\n(To be discovered)")
        write_memory("behavioral", "learning_style.md", "# Learning Style\n\n(To be discovered)")
        
        # Emotional memory
        write_memory("emotional", "patterns.md", "# Emotional Patterns\n\n(To be discovered)")
        
        # Semantic memory
        write_memory("semantic", "facts.md", "# Facts About User\n\n(To be accumulated)")
        
        # Reflection memory
        write_memory("reflection", "daily.md", "# Daily Reflections\n\n(Automatic)")
        write_memory("reflection", "weekly.md", "# Weekly Insights\n\n(Automatic)")
        
        # Episodic memory
        from utils.helpers import get_month_identifier
        write_memory("episodic", f"{get_month_identifier()}.md", f"# Events for {get_month_identifier()}\n\n(Automatic)")
        
        logger.info("Created empty memory structure")
        return True
    
    except Exception as e:
        logger.error(f"Error creating memory structure: {e}")
        return False


__all__ = [
    "run_onboarding_questionnaire",
    "create_empty_memory_structure",
]
