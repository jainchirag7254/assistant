"""
Orchestrator Agent - Main controller and router
"""
from typing import Dict, Optional
from utils.logger import get_logger, log_agent_action
from memory_engine.reader import read_memory

logger = get_logger("aria.agents")


async def orchestrate(user_message: str, state: Dict = None) -> str:
    """
    Main orchestration logic - routes to appropriate agent.

    Args:
        user_message: User's input
        state: Current conversation state

    Returns:
        Response from appropriate agent
    """
    if not state:
        state = {"messages": [], "current_agent": None}

    try:
        # Get user context
        user_profile = read_memory("core", "identity.md")

        # Analyze intent
        intent = analyze_intent(user_message)

        # Route to appropriate agent
        agent = route_to_agent(intent)

        log_agent_action("orchestrator", "route", f"intent={intent}, agent={agent}")

        # For now, return simple response
        return f"Routing to {agent} agent for: {user_message[:50]}"

    except Exception as e:
        logger.error(f"Orchestration error: {e}")
        return "Error in orchestration"


def analyze_intent(message: str) -> str:
    """
    Analyze user intent.

    Returns:
        Intent type (remember, plan, research, code, etc.)
    """
    message_lower = message.lower()

    intents = {
        "remember": ["remember", "save", "store", "note"],
        "plan": ["plan", "goal", "schedule", "organize"],
        "research": ["research", "search", "find", "learn"],
        "code": ["code", "python", "program", "function"],
        "emotion": ["feel", "happy", "sad", "stressed"],
    }

    for intent, keywords in intents.items():
        if any(kw in message_lower for kw in keywords):
            return intent

    return "general"


def route_to_agent(intent: str) -> str:
    """Route based on intent."""
    routes = {
        "remember": "memory_agent",
        "plan": "planner_agent",
        "research": "research_agent",
        "code": "coding_agent",
        "emotion": "psychology_agent",
    }

    return routes.get(intent, "memory_agent")


__all__ = ["orchestrate", "analyze_intent", "route_to_agent"]
