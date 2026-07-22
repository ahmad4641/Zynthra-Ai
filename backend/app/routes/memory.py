from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.core.deps import get_current_user
from app.models.memory import UserMemory
from app.schemas.memory import (
    MemorySaveRequest,
    MemoryResponse,
    MemoryListResponse,
    MemoryDeleteResponse,
)
from app.memory.vector_store import add_memory as vector_add_memory
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/memory", tags=["memory"])


@router.get("/", response_model=MemoryListResponse)
def list_memories(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    """List all active memories for the authenticated user."""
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
    """Manually save a memory for the user."""
    memory = UserMemory(
        user_id=user.id,
        memory=payload.content,
        category=payload.category,
    )
    db.add(memory)
    db.commit()
    db.refresh(memory)

    # Also add to vector store for semantic search
    vector_add_memory(str(user.id), payload.content)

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
    """Soft-delete a memory (sets is_active=False)."""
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


@router.delete("/clear/all", response_model=dict)
def clear_all_memories(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    """Soft-delete all memories for the user."""
    count = (
        db.query(UserMemory)
        .filter(UserMemory.user_id == user.id, UserMemory.is_active == True)
        .update({"is_active": False})
    )
    db.commit()
    return {"message": f"Cleared {count} memories"}
