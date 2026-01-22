from sqlalchemy.orm import Session, joinedload
from src.model.user import User
from src.model.conversation import Conversation

# 1. Get all conversations with user info
def get_conversations_with_users(db: Session):
    return (
        db.query(Conversation)
        .join(User, Conversation.user_id == User.id)
        .add_entity(User)   # returns tuples (Conversation, User)
        .all()
    )

# 2. Get conversations by specific user
def get_conversations_by_user(db: Session, user_id: int):
    return (
        db.query(Conversation)
        .join(User)
        .filter(User.id == user_id)
        .all()
    )

# 3. Get conversations within a date range
def get_conversations_in_date_range(db: Session, start_date, end_date):
    return (
        db.query(Conversation)
        .join(User)
        .filter(Conversation.timestamp >= start_date)
        .filter(Conversation.timestamp <= end_date)
        .all()
    )

# 4. Get conversations and eager-load the user object (no tuple)
def get_conversations_eager(db: Session):
    return (
        db.query(Conversation)
        .options(joinedload(Conversation.user))  # loads related User automatically
        .all()
    )
