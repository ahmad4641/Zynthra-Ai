from typing import Dict, Any
from ..base.base_agent import BaseAgent


class AgentManager:
    """Registers and dispatches tasks to agents."""

    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}

    def register(self, key: str, agent: BaseAgent):
        self.agents[key] = agent

    def get(self, key: str) -> BaseAgent:
        return self.agents.get(key)

    def dispatch(self, key: str, user_input: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        agent = self.get(key)
        if not agent:
            return {"error": f"Agent '{key}' not found"}
        return agent.handle(user_input, context)
