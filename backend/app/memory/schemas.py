from pydantic import BaseModel
from typing import Optional, List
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
    memories: List[MemoryResponse]
    total: int


class MemoryDeleteResponse(BaseModel):
    message: str
    deleted_id: str
