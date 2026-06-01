"""
MCP Server - Model Context Protocol implementation
Exposes all tools as MCP services for Claude
"""
from typing import Dict, List, Optional, Any
from utils.logger import get_logger
from tools.registry import get_tool_registry

logger = get_logger("aria.mcp")


class ARIAMCPServer:
    """ARIA MCP Server implementation."""

    def __init__(self):
        """Initialize MCP server."""
        self.registry = get_tool_registry()
        logger.info(f"MCP Server initialized with {len(self.registry.tools)} tools")

    def list_tools(self) -> List[Dict]:
        """List all available tools."""
        return self.registry.list_tools()

    async def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """
        Execute a tool via MCP.

        Args:
            tool_name: Name of tool to execute
            kwargs: Tool arguments

        Returns:
            Tool execution result
        """
        try:
            result = await self.registry.execute_tool(tool_name, **kwargs)
            logger.info(f"MCP tool executed: {tool_name}")
            return result
        except Exception as e:
            logger.error(f"MCP tool error ({tool_name}): {e}")
            return {"error": str(e)}


# Global MCP server instance
_mcp_server = None


def get_mcp_server() -> ARIAMCPServer:
    """Get global MCP server."""
    global _mcp_server
    if _mcp_server is None:
        _mcp_server = ARIAMCPServer()
    return _mcp_server


__all__ = ["ARIAMCPServer", "get_mcp_server"]
