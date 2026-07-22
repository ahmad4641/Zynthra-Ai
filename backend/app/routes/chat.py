from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.core.deps import get_current_user
from app.schemas.chat import ChatSendRequest, ChatSendResponse
from app.models.chat import Chat, Message
from app.ai_router.router import dispatch

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/send", response_model=ChatSendResponse)
def send_message(
    payload: ChatSendRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    # Get or create chat
    if payload.chat_id:
        chat = db.query(Chat).filter(Chat.id == payload.chat_id).first()
    else:
        chat = Chat(user_id=user.id, title=payload.message[:40], model=payload.model)
        db.add(chat)
        db.commit()
        db.refresh(chat)

    # Save user message
    user_msg = Message(chat_id=chat.id, role="user", content=payload.message)
    db.add(user_msg)
    db.commit()

    # Get AI response via the Advanced Router
    reply_text, model_used = dispatch(payload.message, user_id=str(user.id), explicit_model=payload.model)

    # Save AI message
    ai_msg = Message(chat_id=chat.id, role="assistant", content=reply_text)
    db.add(ai_msg)
    db.commit()

from fastapi.responses import StreamingResponse

@router.post("/stream")
def stream_message(
    payload: ChatSendRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    if payload.chat_id:
        chat = db.query(Chat).filter(Chat.id == payload.chat_id).first()
    else:
        chat = Chat(user_id=user.id, title=payload.message[:40], model=payload.model)
        db.add(chat)
        db.commit()
        db.refresh(chat)

    user_msg = Message(chat_id=chat.id, role="user", content=payload.message)
    db.add(user_msg)
    db.commit()

    # The dispatch_stream will return a generator yielding SSE strings
    from app.ai_router.router import dispatch_stream
    stream_generator, model_used = dispatch_stream(payload.message, user_id=str(user.id), explicit_model=payload.model)

    def stream_and_save():
        full_content = ""
        for chunk in stream_generator:
            yield chunk
            # If we wanted to save the final message, we could parse the content_delta here
            # For simplicity in this demo, we'll assume the client gets the data directly.
        
    return StreamingResponse(stream_and_save(), media_type="text/event-stream")



@router.get("/history/{chat_id}")
def get_history(
    chat_id: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    messages = db.query(Message).filter(Message.chat_id == chat_id).order_by(Message.created_at).all()
    return [{"role": m.role, "content": m.content} for m in messages]
