"""
ARIA Logging System
Structured logging for all system components
"""
import logging
import sys
from pathlib import Path
from datetime import datetime
from pythonjsonlogger import jsonlogger
from config.settings import settings


def setup_logging() -> None:
    """
    Setup logging for entire ARIA system.
    Creates separate loggers for different components.
    """
    # Create logs directory
    log_path = settings.log_path
    log_path.mkdir(parents=True, exist_ok=True)

    # Root logger configuration
    root_logger = logging.getLogger("aria")
    root_logger.setLevel(settings.log_level)

    # Console handler (always)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(settings.log_level)
    console_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    console_handler.setFormatter(console_formatter)
    root_logger.addHandler(console_handler)

    # File handler for general logs
    general_log_file = log_path / "aria.log"
    file_handler = logging.FileHandler(general_log_file)
    file_handler.setLevel(settings.log_level)
    file_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    file_handler.setFormatter(file_formatter)
    root_logger.addHandler(file_handler)

    # Separate logger for conversations
    conversation_logger = logging.getLogger("aria.conversation")
    conv_file = log_path / "conversations.jsonl"
    conv_handler = logging.FileHandler(conv_file)
    conv_formatter = jsonlogger.JsonFormatter()
    conv_handler.setFormatter(conv_formatter)
    conversation_logger.addHandler(conv_handler)
    conversation_logger.setLevel(logging.INFO)

    # Separate logger for agents
    agent_logger = logging.getLogger("aria.agents")
    agent_file = log_path / "agents.jsonl"
    agent_handler = logging.FileHandler(agent_file)
    agent_formatter = jsonlogger.JsonFormatter()
    agent_handler.setFormatter(agent_formatter)
    agent_logger.addHandler(agent_handler)
    agent_logger.setLevel(logging.INFO)

    # Separate logger for memory operations
    memory_logger = logging.getLogger("aria.memory")
    memory_file = log_path / "memory.jsonl"
    memory_handler = logging.FileHandler(memory_file)
    memory_formatter = jsonlogger.JsonFormatter()
    memory_handler.setFormatter(memory_formatter)
    memory_logger.addHandler(memory_handler)
    memory_logger.setLevel(logging.INFO)

    # Separate logger for errors
    error_logger = logging.getLogger("aria.error")
    error_file = log_path / "errors.jsonl"
    error_handler = logging.FileHandler(error_file)
    error_formatter = jsonlogger.JsonFormatter()
    error_handler.setFormatter(error_formatter)
    error_logger.addHandler(error_handler)
    error_logger.setLevel(logging.ERROR)

    # Audit logger (if enabled)
    if settings.enable_audit_log:
        audit_logger = logging.getLogger("aria.audit")
        audit_file = log_path / "audit.jsonl"
        audit_handler = logging.FileHandler(audit_file)
        audit_formatter = jsonlogger.JsonFormatter()
        audit_handler.setFormatter(audit_formatter)
        audit_logger.addHandler(audit_handler)
        audit_logger.setLevel(logging.INFO)


def get_logger(name: str) -> logging.Logger:
    """
    Get logger for a specific component.

    Args:
        name: Component name (e.g., "aria.agents.memory_agent")

    Returns:
        Configured logger instance
    """
    return logging.getLogger(name)


def log_conversation(role: str, content: str, metadata: dict = None) -> None:
    """
    Log a conversation message.

    Args:
        role: "user" or "assistant"
        content: Message content
        metadata: Optional metadata (agent used, tools, etc.)
    """
    logger = get_logger("aria.conversation")
    logger.info(
        "message",
        extra={
            "timestamp": datetime.now().isoformat(),
            "role": role,
            "content": content[:500],  # Truncate long messages
            **(metadata or {}),
        },
    )


def log_agent_action(agent_name: str, action: str, result: str, metadata: dict = None) -> None:
    """
    Log an agent action.

    Args:
        agent_name: Name of agent
        action: What the agent did
        result: Result of action
        metadata: Optional metadata
    """
    logger = get_logger("aria.agents")
    logger.info(
        "agent_action",
        extra={
            "timestamp": datetime.now().isoformat(),
            "agent": agent_name,
            "action": action,
            "result": result[:200],
            **(metadata or {}),
        },
    )


def log_memory_operation(operation: str, memory_type: str, file: str = None, metadata: dict = None) -> None:
    """
    Log a memory operation.

    Args:
        operation: "read", "write", "update", etc.
        memory_type: Type of memory
        file: Specific file (optional)
        metadata: Optional metadata
    """
    logger = get_logger("aria.memory")
    logger.info(
        "memory_operation",
        extra={
            "timestamp": datetime.now().isoformat(),
            "operation": operation,
            "memory_type": memory_type,
            "file": file,
            **(metadata or {}),
        },
    )


def log_audit(action: str, actor: str, target: str, status: str, metadata: dict = None) -> None:
    """
    Log an audit event.

    Args:
        action: What was done
        actor: Who/what did it
        target: What was affected
        status: "success", "denied", "failed"
        metadata: Optional metadata
    """
    if not settings.enable_audit_log:
        return

    logger = get_logger("aria.audit")
    logger.info(
        "audit",
        extra={
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "actor": actor,
            "target": target,
            "status": status,
            **(metadata or {}),
        },
    )


# Initialize logging on module import
setup_logging()

__all__ = [
    "setup_logging",
    "get_logger",
    "log_conversation",
    "log_agent_action",
    "log_memory_operation",
    "log_audit",
]
