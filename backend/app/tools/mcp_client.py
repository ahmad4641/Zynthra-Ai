import asyncio
import logging
from typing import Any, List
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from app.tools import BaseTool, _REGISTRY

logger = logging.getLogger(__name__)

class MCPServerManager:
    def __init__(self, command: str, args: List[str]):
        self.command = command
        self.args = args
        self.server_parameters = StdioServerParameters(command=self.command, args=self.args, env=None)
        
    def _run_sync(self, coro):
        return asyncio.run(coro)

    def fetch_and_register_tools(self) -> List[str]:
        """Fetches tools from the MCP server and registers them globally in Zynthra."""
        return self._run_sync(self._fetch_and_register_tools_async())

    async def _fetch_and_register_tools_async(self) -> List[str]:
        registered_names = []
        try:
            async with stdio_client(self.server_parameters) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    mcp_tools_res = await session.list_tools()
                    
                    for mcp_tool in mcp_tools_res.tools:
                        # Prefix the tool name to avoid collisions
                        tool_name = f"mcp_{mcp_tool.name}"
                        
                        # We need to capture the command and args for the closure
                        cmd = self.command
                        cmd_args = self.args
                        original_mcp_name = mcp_tool.name
                        
                        class DynamicMCPTool(BaseTool):
                            name = tool_name
                            description = mcp_tool.description or f"MCP tool: {original_mcp_name}"
                            parameters = mcp_tool.inputSchema
                            
                            def execute(self, **kwargs) -> str:
                                logger.info(f"Executing MCP Tool {original_mcp_name} with args {kwargs}")
                                return asyncio.run(self._execute_async(kwargs))
                                
                            async def _execute_async(self, kwargs):
                                params = StdioServerParameters(command=cmd, args=cmd_args, env=None)
                                async with stdio_client(params) as (r, w):
                                    async with ClientSession(r, w) as sess:
                                        await sess.initialize()
                                        res = await sess.call_tool(original_mcp_name, arguments=kwargs)
                                        # Format the result content which is a list of TextContent/ImageContent etc
                                        if hasattr(res, 'content'):
                                            return "\n".join([str(c.text) if hasattr(c, 'text') else str(c) for c in res.content])
                                        return str(res)
                                        
                        # Register the tool instance
                        instance = DynamicMCPTool()
                        _REGISTRY[instance.name] = instance
                        registered_names.append(instance.name)
                        logger.info(f"Successfully registered MCP Tool: {instance.name}")
        except Exception as e:
            logger.error(f"Failed to fetch MCP tools from {self.command} {self.args}: {e}")
            
        return registered_names
