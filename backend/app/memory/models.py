from dataclasses import dataclass
from typing import List, Optional


@dataclass
class MemoryFact:
    content: str
    category: str
    source: str = "user"


@dataclass
class MemoryContext:
    user_id: str
    prompt: str
    memories: List[str]
    project_context: Optional[str] = None

    def render(self) -> str:
        parts: List[str] = []
        if self.project_context:
            parts.append(self.project_context)

        if self.memories:
            parts.append("### USER MEMORY & FACTS ###\nYou know the following about this user:")
            parts.extend([f"- {memory}" for memory in self.memories])

        return "\n\n".join(parts).strip()
