import json
import logging
from typing import Any, Callable, Dict, Optional

logger = logging.getLogger(__name__)


class BaseTool:
    """Base class for all AI tools in Zynthra."""
    name: str = ""
    description: str = ""
    parameters: dict = {}  # JSON Schema of the input parameters

    def execute(self, **kwargs) -> Any:
        raise NotImplementedError("Tool must implement execute method")

    def to_openai_schema(self) -> dict:
        """Returns the tool schema in the format expected by OpenAI / OpenRouter."""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            }
        }


# Tool Registry
_REGISTRY: Dict[str, BaseTool] = {}

def register_tool(tool_class: type[BaseTool]):
    """Decorator to register a tool."""
    tool_instance = tool_class()
    _REGISTRY[tool_instance.name] = tool_instance
    return tool_class

def get_tool(name: str) -> Optional[BaseTool]:
    """Retrieve a tool by name."""
    return _REGISTRY.get(name)

def get_all_tools() -> list[BaseTool]:
    """Get all registered tools."""
    return list(_REGISTRY.values())

def get_tools_for_agent(tool_names: list[str]) -> list[BaseTool]:
    """Get specific tools for an agent."""
    return [get_tool(name) for name in tool_names if get_tool(name)]
