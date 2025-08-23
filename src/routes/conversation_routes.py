from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database import get_db
from src.services import message_service

router = APIRouter()

@router.get("/conversations")
def list_conversations(db: Session = Depends(get_db)):
    conversations = message_service.get_conversations_with_users(db)
    return [
        {
            "conversation_id": c.id,
            "message": c.message,
            "response": c.response,
            "timestamp": c.timestamp,
            "user": {
                "id": u.id,
                "username": u.username,
                "email": u.email
            }
        }
        for c, u in conversations
    ]
