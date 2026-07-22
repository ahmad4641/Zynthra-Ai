from pydantic import BaseModel
from typing import Optional


class ChatSendRequest(BaseModel):
    chat_id: Optional[str] = None
    message: str
    model: str = "auto"


class ChatSendResponse(BaseModel):
    chat_id: str
    reply: str
    model_used: str
