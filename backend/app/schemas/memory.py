from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class MemorySaveRequest(BaseModel):
    content: str
    category: str = "general"


class MemoryResponse(BaseModel):
    id: str
    memory: str
    category: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class MemoryListResponse(BaseModel):
    memories: list[MemoryResponse]
    total: int


class MemoryDeleteResponse(BaseModel):
    message: str
    deleted_id: str
