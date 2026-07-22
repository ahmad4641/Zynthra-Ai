from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.core.deps import get_current_user
from app.database import get_db
from sqlalchemy.orm import Session
from app.memory.service import save_memory_fact, retrieve_memory_context
from app.schemas.memory import (
    MemorySaveRequest,
    MemoryResponse,
    MemoryListResponse,
    MemoryDeleteResponse,
)
from app.models.memory import UserMemory
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/memory", tags=["memory"])


@router.get("/context")
def get_memory_context(
    prompt: str,
    user=Depends(get_current_user),
):
    """Retrieve a rendered memory context for a given prompt."""
    memory_context = retrieve_memory_context(str(user.id), prompt)
    return {"context": memory_context.render(), "memories": memory_context.memories}


@router.get("/", response_model=MemoryListResponse)
def list_memories(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    memories = (
        db.query(UserMemory)
        .filter(UserMemory.user_id == user.id, UserMemory.is_active == True)
        .order_by(UserMemory.created_at.desc())
        .all()
    )
    return MemoryListResponse(
        memories=[
            MemoryResponse(
                id=str(m.id),
                memory=m.memory,
                category=m.category or "general",
                is_active=m.is_active,
                created_at=m.created_at,
            )
            for m in memories
        ],
        total=len(memories),
    )


@router.post("/save", response_model=MemoryResponse)
def save_memory_manual(
    payload: MemorySaveRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    memory = save_memory_fact(str(user.id), payload.content, payload.category)
    return MemoryResponse(
        id=str(memory.id),
        memory=memory.memory,
        category=memory.category or "general",
        is_active=memory.is_active,
        created_at=memory.created_at,
    )


@router.delete("/{memory_id}", response_model=MemoryDeleteResponse)
def delete_memory(
    memory_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    memory = (
        db.query(UserMemory)
        .filter(UserMemory.id == memory_id, UserMemory.user_id == user.id)
        .first()
    )
    if not memory:
        raise HTTPException(status_code=404, detail="Memory not found")

    memory.is_active = False
    db.commit()

    return MemoryDeleteResponse(
        message="Memory deleted successfully",
        deleted_id=str(memory.id),
    )
