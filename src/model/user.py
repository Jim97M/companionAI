from sqlalchemy import Column, BigInteger, String, DateTime
from sqlalchemy.orm import relationship
from src.database import Base

class User(Base):
    __tablename__ = "users"   # Must match your existing table name

    id = Column(BigInteger, primary_key=True, index=True)
    username = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=False, unique=True)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)

    # Relationship with conversations
    conversations = relationship("Conversation", back_populates="user")
