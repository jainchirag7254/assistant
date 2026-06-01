"""
Tool Registry - Central registry of all available tools
"""
from typing import Dict, Any, Callable, List, Optional
from utils.logger import get_logger

logger = get_logger("aria.tools")


class ToolRegistry:
    """Central registry for all available tools."""

    def __init__(self):
        """Initialize tool registry."""
        self.tools: Dict[str, Dict[str, Any]] = {}
        self._load_all_tools()

    def _load_all_tools(self):
        """Load all tools from modules."""
        try:
            # Browser tools
            from tools.browser import browse, screenshot
            self.register_tool(
                "browser:browse",
                browse,
                "Browse URLs and extract content",
                ["url"]
            )
            self.register_tool(
                "browser:screenshot",
                screenshot,
                "Take browser screenshot",
                ["url"]
            )

            # Filesystem tools
            from tools.filesystem import read_file, write_file, list_files
            self.register_tool(
                "filesystem:read",
                read_file,
                "Read file contents",
                ["filepath"]
            )
            self.register_tool(
                "filesystem:write",
                write_file,
                "Write to file",
                ["filepath", "content"]
            )
            self.register_tool(
                "filesystem:list",
                list_files,
                "List directory contents",
                ["directory"]
            )

            # Web search tools
            from tools.web_search import search, get_page_content
            self.register_tool(
                "web_search:search",
                search,
                "Search the web",
                ["query"]
            )
            self.register_tool(
                "web_search:get_page",
                get_page_content,
                "Get page content",
                ["url"]
            )

            # WhatsApp tools
            from tools.whatsapp import send_message, read_messages, create_group
            self.register_tool(
                "whatsapp:send",
                send_message,
                "Send WhatsApp message",
                ["phone_number", "message"]
            )
            self.register_tool(
                "whatsapp:read",
                read_messages,
                "Read WhatsApp messages",
                ["limit"]
            )
            self.register_tool(
                "whatsapp:create_group",
                create_group,
                "Create WhatsApp group",
                ["group_name", "members"]
            )

            # Telegram tools
            from tools.telegram import (
                send_telegram_message,
                read_telegram_messages,
                setup_telegram_webhook,
            )
            self.register_tool(
                "telegram:send",
                send_telegram_message,
                "Send Telegram message",
                ["chat_id", "message"]
            )
            self.register_tool(
                "telegram:read",
                read_telegram_messages,
                "Read Telegram messages",
                ["limit"]
            )
            self.register_tool(
                "telegram:webhook",
                setup_telegram_webhook,
                "Setup Telegram webhook",
                []
            )

            # Gmail tools
            from tools.gmail import send_email, read_emails, search_emails, delete_email
            self.register_tool(
                "gmail:send",
                send_email,
                "Send email",
                ["to", "subject", "body"]
            )
            self.register_tool(
                "gmail:read",
                read_emails,
                "Read emails",
                ["limit", "folder"]
            )
            self.register_tool(
                "gmail:search",
                search_emails,
                "Search emails",
                ["query", "limit"]
            )
            self.register_tool(
                "gmail:delete",
                delete_email,
                "Delete email",
                ["email_id"]
            )

            # Calendar tools
            from tools.calendar_tool import (
                create_event,
                get_events,
                update_event,
                delete_event,
            )
            self.register_tool(
                "calendar:create",
                create_event,
                "Create calendar event",
                ["title", "start_time", "end_time"]
            )
            self.register_tool(
                "calendar:get",
                get_events,
                "Get calendar events",
                ["start_date", "end_date", "limit"]
            )
            self.register_tool(
                "calendar:update",
                update_event,
                "Update event",
                ["event_id"]
            )
            self.register_tool(
                "calendar:delete",
                delete_event,
                "Delete event",
                ["event_id"]
            )

            # Code executor tools
            from tools.code_executor import execute_python, test_code, analyze_code
            self.register_tool(
                "code_executor:execute",
                execute_python,
                "Execute Python code",
                ["code", "timeout"]
            )
            self.register_tool(
                "code_executor:test",
                test_code,
                "Test code",
                ["code", "test_inputs"]
            )
            self.register_tool(
                "code_executor:analyze",
                analyze_code,
                "Analyze code",
                ["code"]
            )

            logger.info(f"Loaded {len(self.tools)} tools")

        except Exception as e:
            logger.error(f"Error loading tools: {e}")

    def register_tool(
        self,
        name: str,
        func: Callable,
        description: str,
        parameters: List[str],
    ):
        """
        Register a tool.

        Args:
            name: Tool name (format: category:action)
            func: Callable function
            description: Tool description
            parameters: Required parameters
        """
        self.tools[name] = {
            "name": name,
            "func": func,
            "description": description,
            "parameters": parameters,
        }
        logger.debug(f"Registered tool: {name}")

    def get_tool(self, name: str) -> Optional[Dict[str, Any]]:
        """
        Get tool by name.

        Args:
            name: Tool name

        Returns:
            Tool definition or None
        """
        return self.tools.get(name)

    def list_tools(self) -> List[Dict[str, str]]:
        """
        List all available tools.

        Returns:
            List of tool definitions
        """
        return [
            {
                "name": tool["name"],
                "description": tool["description"],
                "parameters": tool["parameters"],
            }
            for tool in self.tools.values()
        ]

    async def execute_tool(self, name: str, **kwargs) -> Any:
        """
        Execute a tool.

        Args:
            name: Tool name
            kwargs: Tool arguments

        Returns:
            Tool result
        """
        try:
            tool = self.get_tool(name)
            if not tool:
                logger.error(f"Tool not found: {name}")
                return {"error": f"Tool not found: {name}"}

            func = tool["func"]
            result = await func(**kwargs) if hasattr(func, "__await__") else func(**kwargs)
            logger.info(f"Tool executed: {name}")
            return result

        except Exception as e:
            logger.error(f"Tool execution error ({name}): {e}")
            return {"error": str(e)}


# Global registry instance
_registry = None


def get_tool_registry() -> ToolRegistry:
    """Get global tool registry instance."""
    global _registry
    if _registry is None:
        _registry = ToolRegistry()
    return _registry


__all__ = ["ToolRegistry", "get_tool_registry"]
