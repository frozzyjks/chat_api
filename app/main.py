from fastapi import FastAPI, Depends, HTTPException, Query
from sqlmodel import SQLModel, Session, select
from .database import engine, get_session
from .models import Chat, Message
from .schemas import ChatCreate, MessageCreate

from app.db import get_engine
from sqlmodel import SQLModel

app = FastAPI()

engine = get_engine()

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.post("/chats/")
def create_chat(data: ChatCreate, session: Session = Depends(get_session)):
    chat = Chat(title=data.title.strip())
    session.add(chat)
    session.commit()
    session.refresh(chat)
    return chat

@app.post("/chats/{chat_id}/messages/")
def create_message(chat_id: int, data: MessageCreate, session: Session = Depends(get_session)):
    if not session.get(Chat, chat_id):
        raise HTTPException(status_code=404, detail="Chat not found")
    msg = Message(chat_id=chat_id, text=data.text.strip())
    session.add(msg)
    session.commit()
    return msg

@app.get("/chats/{chat_id}")
def get_chat(chat_id: int, limit: int = Query(20, le=100), session: Session = Depends(get_session)):
    chat = session.get(Chat, chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    messages = session.exec(
        select(Message).where(Message.chat_id == chat_id).order_by(Message.created_at.desc()).limit(limit)
    ).all()
    return {"chat": chat, "messages": list(reversed(messages))}

@app.delete("/chats/{chat_id}", status_code=204)
def delete_chat(chat_id: int, session: Session = Depends(get_session)):
    chat = session.get(Chat, chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    session.delete(chat)
    session.commit()
