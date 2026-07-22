import logging
from typing import List
from app.database import SessionLocal
from app.memory.retriever import retrieve_relevant_memories
from app.models.memory import UserMemory
from app.memory.models import MemoryFact, MemoryContext
from app.memory.vector_store import add_memory as add_memory_to_vector

logger = logging.getLogger(__name__)


MEMORY_CATEGORIES = [
    "personal",
    "company",
    "project",
    "preference",
    "goal",
    "skill",
    "deadline",
    "general",
]


def save_memory_fact(user_id: str, memory_text: str, category: str = "general") -> UserMemory:
    db: Session = SessionLocal()
    category = category if category in MEMORY_CATEGORIES else "general"

    memory = UserMemory(
        user_id=user_id,
        memory=memory_text,
        category=category,
    )
    db.add(memory)
    db.commit()
    db.refresh(memory)

    try:
        add_memory_to_vector(user_id, memory_text)
    except Exception:
        logger.warning("Vector store add failed; saved only to SQL database.")

    db.close()
    return memory


def save_user_facts(user_id: str, facts: List[MemoryFact]) -> List[UserMemory]:
    saved = []
    for fact in facts:
        saved.append(save_memory_fact(user_id, fact.content, fact.category))
    return saved


def retrieve_memory_context(user_id: str, prompt: str, top_k: int = 5, project_context: str | None = None) -> MemoryContext:
    memories = retrieve_relevant_memories(user_id, prompt, top_k=top_k)
    return MemoryContext(user_id=user_id, prompt=prompt, memories=memories, project_context=project_context)


def enrich_prompt_with_memory(prompt: str, memory_context: MemoryContext) -> str:
    context = memory_context.render()
    if not context:
        return prompt
    return f"{prompt}\n\n{context}"
