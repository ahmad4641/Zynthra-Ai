from typing import Any, Dict, Optional


class BaseAgent:
    """Base class for all agents. Subclass and implement `handle` method."""

    def __init__(self, name: str, memory_manager: Optional[Any] = None):
        self.name = name
        self.memory = memory_manager

    def handle(self, user_input: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Process a user input and return a response dictionary.

        Return format: {"response": str, "metadata": {...}}
        """
        raise NotImplementedError("Agents must implement handle()")

    def save_memory(self, user_id: str, category: str, content: str, importance: int = 25):
        if self.memory:
            return self.memory.save_memory(user_id=user_id, category=category, content=content, importance=importance)
        return None
