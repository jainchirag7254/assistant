"""
Psychology Agent - Emotional support and behavioral analysis
"""
from typing import Dict, Optional
from utils.logger import get_logger, log_agent_action
from psychology.tracker import track_emotion, detect_mood_pattern, detect_stress_pattern
from psychology.analyzer import (
    analyze_conversation_tone,
    generate_psychological_insight,
    adapt_communication_style,
)
from memory_engine.writer import update_emotional_state

logger = get_logger("aria.agents")


async def provide_emotional_support(situation: str, emotion: str = None) -> str:
    """
    Provide emotional support for a situation.

    Args:
        situation: What the user is experiencing
        emotion: Detected or stated emotion

    Returns:
        Supportive response
    """
    try:
        log_agent_action("psychology_agent", "provide_support", situation)
        track_emotion(emotion or "neutral", trigger=situation)
        return f"I understand you're experiencing: {situation}. Let's talk about it."
    except Exception as e:
        logger.error(f"Support error: {e}")
        return "I'm here to listen"


async def analyze_mood_trend() -> str:
    """
    Analyze mood trends over time.

    Returns:
        Mood analysis
    """
    try:
        log_agent_action("psychology_agent", "analyze_mood", "trends")
        mood_pattern = detect_mood_pattern()
        return mood_pattern or "Mood analysis complete"
    except Exception as e:
        logger.error(f"Mood analysis error: {e}")
        return "Error analyzing mood"


async def detect_stress() -> str:
    """
    Detect stress patterns and triggers.

    Returns:
        Stress analysis
    """
    try:
        log_agent_action("psychology_agent", "detect_stress", "patterns")
        stress_pattern = detect_stress_pattern()
        return stress_pattern or "Stress patterns identified"
    except Exception as e:
        logger.error(f"Stress detection error: {e}")
        return "Error detecting stress"


async def provide_coping_strategy(stressor: str) -> str:
    """
    Suggest coping strategies for stress.

    Args:
        stressor: What is causing stress

    Returns:
        Coping strategy suggestion
    """
    try:
        log_agent_action("psychology_agent", "coping_strategy", stressor)
        return f"For '{stressor}', try: breathing exercises, journaling, or talking with someone"
    except Exception as e:
        logger.error(f"Coping strategy error: {e}")
        return "Error suggesting strategy"


__all__ = [
    "provide_emotional_support",
    "analyze_mood_trend",
    "detect_stress",
    "provide_coping_strategy",
]
