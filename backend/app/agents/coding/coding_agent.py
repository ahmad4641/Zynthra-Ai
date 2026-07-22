from typing import Dict, Any, Optional
from ..base.base_agent import BaseAgent


class CodingAgent(BaseAgent):
    def __init__(self, memory_manager: Optional[Any] = None):
        super().__init__(name="coding", memory_manager=memory_manager)

    def handle(self, user_input: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        # Simple placeholder implementation: echo and save a memory note
        response = f"[CodingAgent] Received: {user_input}"
        # optionally save important facts
        if context and context.get("user_id"):
            self.save_memory(user_id=context.get("user_id"), category="Projects", content=user_input, importance=25)
        return {"response": response}
