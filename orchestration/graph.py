"""
LangGraph Orchestration - Main agent graph for ARIA
"""
from typing import Any, Dict, Optional, List
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from orchestration.state import ARIAState, create_initial_state
from agents import (
    orchestrator,
    memory_agent,
    planner_agent,
    research_agent,
    coding_agent,
    reflection_agent,
    psychology_agent,
    teaching_agent,
    skill_creator_agent,
    tool_builder_agent,
    automation_agent,
)
from utils.logger import get_logger

logger = get_logger("aria.orchestration")


# Create the state graph
workflow = StateGraph(ARIAState)


# Define node functions
async def orchestrator_node(state: ARIAState) -> ARIAState:
    """Route user message to appropriate agent."""
    try:
        # Get user's latest message
        last_msg = state.get_last_message()
        if not last_msg or last_msg.role != "user":
            return state

        # Analyze intent and route
        intent = orchestrator.analyze_intent(last_msg.content)
        agent_name = orchestrator.route_to_agent(intent)

        state.set_current_agent(agent_name)
        logger.info(f"Routed to {agent_name} for intent: {intent}")

        return state
    except Exception as e:
        logger.error(f"Orchestrator error: {e}")
        return state


async def memory_agent_node(state: ARIAState) -> ARIAState:
    """Handle memory operations."""
    try:
        last_msg = state.get_last_message()
        if not last_msg:
            return state

        response = await memory_agent.handle_memory_request(
            last_msg.content, action="read"
        )
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Memory agent error: {e}")
        state.add_message("assistant", f"Memory error: {e}")
        return state


async def planner_agent_node(state: ARIAState) -> ARIAState:
    """Handle planning operations."""
    try:
        response = await planner_agent.plan_goals(state.task_queue)
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Planner error: {e}")
        state.add_message("assistant", f"Planning error: {e}")
        return state


async def research_agent_node(state: ARIAState) -> ARIAState:
    """Handle research operations."""
    try:
        last_msg = state.get_last_message()
        if not last_msg:
            return state

        response = await research_agent.research(last_msg.content)
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Research error: {e}")
        state.add_message("assistant", f"Research error: {e}")
        return state


async def coding_agent_node(state: ARIAState) -> ARIAState:
    """Handle coding operations."""
    try:
        last_msg = state.get_last_message()
        if not last_msg:
            return state

        response = await coding_agent.generate_code(last_msg.content)
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Coding error: {e}")
        state.add_message("assistant", f"Coding error: {e}")
        return state


async def reflection_agent_node(state: ARIAState) -> ARIAState:
    """Handle reflection operations."""
    try:
        response = await reflection_agent.reflect_on_day()
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Reflection error: {e}")
        state.add_message("assistant", f"Reflection error: {e}")
        return state


async def psychology_agent_node(state: ARIAState) -> ARIAState:
    """Handle psychology/emotion operations."""
    try:
        last_msg = state.get_last_message()
        if not last_msg:
            return state

        response = await psychology_agent.provide_emotional_support(last_msg.content)
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Psychology error: {e}")
        state.add_message("assistant", f"Psychology error: {e}")
        return state


async def teaching_agent_node(state: ARIAState) -> ARIAState:
    """Handle teaching/explanation operations."""
    try:
        last_msg = state.get_last_message()
        if not last_msg:
            return state

        response = await teaching_agent.explain_concept(last_msg.content)
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Teaching error: {e}")
        state.add_message("assistant", f"Teaching error: {e}")
        return state


async def skill_creator_agent_node(state: ARIAState) -> ARIAState:
    """Handle skill creation operations."""
    try:
        last_msg = state.get_last_message()
        if not last_msg:
            return state

        response = await skill_creator_agent.detect_and_create_skill(
            last_msg.content
        )
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Skill creator error: {e}")
        state.add_message("assistant", f"Skill creation error: {e}")
        return state


async def tool_builder_agent_node(state: ARIAState) -> ARIAState:
    """Handle tool building operations."""
    try:
        response = await tool_builder_agent.design_tool("new_tool", "specification")
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Tool builder error: {e}")
        state.add_message("assistant", f"Tool building error: {e}")
        return state


async def automation_agent_node(state: ARIAState) -> ARIAState:
    """Handle automation/workflow operations."""
    try:
        response = await automation_agent.create_workflow("workflow", state.task_queue)
        state.add_message("assistant", response)
        return state
    except Exception as e:
        logger.error(f"Automation error: {e}")
        state.add_message("assistant", f"Automation error: {e}")
        return state


# Routing logic
def router(state: ARIAState) -> str:
    """Route to appropriate agent based on current_agent."""
    agent_map = {
        "memory_agent": "memory",
        "planner_agent": "planner",
        "research_agent": "research",
        "coding_agent": "coding",
        "reflection_agent": "reflection",
        "psychology_agent": "psychology",
        "teaching_agent": "teaching",
        "skill_creator_agent": "skill_creator",
        "tool_builder_agent": "tool_builder",
        "automation_agent": "automation",
    }

    current = state.current_agent or "memory_agent"
    route = agent_map.get(current, "memory")
    logger.info(f"Routing to: {route}")
    return route


# Add nodes to workflow
workflow.add_node("orchestrator", orchestrator_node)
workflow.add_node("memory", memory_agent_node)
workflow.add_node("planner", planner_agent_node)
workflow.add_node("research", research_agent_node)
workflow.add_node("coding", coding_agent_node)
workflow.add_node("reflection", reflection_agent_node)
workflow.add_node("psychology", psychology_agent_node)
workflow.add_node("teaching", teaching_agent_node)
workflow.add_node("skill_creator", skill_creator_agent_node)
workflow.add_node("tool_builder", tool_builder_agent_node)
workflow.add_node("automation", automation_agent_node)

# Add edges
workflow.add_edge(START, "orchestrator")
workflow.add_conditional_edges("orchestrator", router)

# Each agent goes back to END
for agent in [
    "memory",
    "planner",
    "research",
    "coding",
    "reflection",
    "psychology",
    "teaching",
    "skill_creator",
    "tool_builder",
    "automation",
]:
    workflow.add_edge(agent, END)

# Compile with memory
memory = MemorySaver()
graph = workflow.compile(checkpointer=memory)


async def process_message(user_message: str, thread_id: str = None) -> Dict[str, Any]:
    """
    Process a user message through the agent graph.

    Args:
        user_message: User's input
        thread_id: Conversation thread ID (for state persistence)

    Returns:
        Agent response and updated state
    """
    try:
        # Create initial state
        state = create_initial_state()
        if thread_id:
            state.session_id = thread_id

        # Add user message
        state.add_message("user", user_message)

        # Run through graph
        config = {"configurable": {"thread_id": state.session_id}}
        output_state = await graph.ainvoke(
            {
                "messages": state.messages,
                "conversation_history": state.conversation_history,
                "memory_context": state.memory_context,
                "psychology_context": state.psychology_context,
                "current_agent": state.current_agent,
                "active_skill": state.active_skill,
                "task_queue": state.task_queue,
                "user_emotion": state.user_emotion,
                "pending_permissions": state.pending_permissions,
                "session_id": state.session_id,
                "created_at": state.created_at,
            },
            config,
        )

        # Extract response
        if output_state.get("messages"):
            last_response = output_state["messages"][-1]
            if hasattr(last_response, "content"):
                return {
                    "status": "ok",
                    "response": last_response.content,
                    "thread_id": state.session_id,
                    "state": output_state,
                }

        return {
            "status": "ok",
            "response": "Processing complete",
            "thread_id": state.session_id,
            "state": output_state,
        }

    except Exception as e:
        logger.error(f"Graph processing error: {e}")
        return {
            "status": "error",
            "response": f"Error: {e}",
            "error": str(e),
        }


__all__ = ["graph", "process_message", "create_initial_state"]
