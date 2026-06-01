"""
ARIA Orchestration State - Shared state for agents (LangGraph)
"""
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Message:
    """Conversation message."""
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ARIAState:
    """
    Shared state across all agents.
    Used by LangGraph for state management.
    """
    # Conversation
    messages: List[Message] = field(default_factory=list)
    conversation_history: List[tuple] = field(default_factory=list)
    
    # Context
    memory_context: str = ""
    psychology_context: str = ""
    
    # Task tracking
    current_agent: Optional[str] = None
    active_skill: Optional[str] = None
    task_queue: List[str] = field(default_factory=list)
    
    # User state
    user_emotion: str = "neutral"
    current_mood: int = 5  # 1-10 scale
    
    # Permissions
    pending_permissions: List[Dict] = field(default_factory=list)
    
    # Metadata
    session_id: str = ""
    created_at: datetime = field(default_factory=datetime.now)
    
    def add_message(self, role: str, content: str, metadata: Dict = None):
        """Add message to conversation."""
        msg = Message(role, content, datetime.now(), metadata or {})
        self.messages.append(msg)
        self.conversation_history.append((role, content))
    
    def get_last_message(self) -> Optional[Message]:
        """Get last message."""
        return self.messages[-1] if self.messages else None
    
    def get_conversation_text(self) -> str:
        """Get full conversation as text."""
        lines = []
        for role, content in self.conversation_history:
            lines.append(f"{role}: {content}")
        return "\n".join(lines)
    
    def set_current_agent(self, agent_name: str):
        """Set current agent."""
        self.current_agent = agent_name
    
    def add_to_task_queue(self, task: str):
        """Add task to queue."""
        self.task_queue.append(task)
    
    def pop_task(self) -> Optional[str]:
        """Pop task from queue."""
        return self.task_queue.pop(0) if self.task_queue else None
    
    def request_permission(self, tool: str, action: str, reason: str = ""):
        """Request permission."""
        self.pending_permissions.append({
            "tool": tool,
            "action": action,
            "reason": reason,
            "requested_at": datetime.now().isoformat(),
        })


def create_initial_state() -> ARIAState:
    """Create initial ARIA state."""
    import uuid
    state = ARIAState()
    state.session_id = str(uuid.uuid4())
    return state


__all__ = ["Message", "ARIAState", "create_initial_state"]
