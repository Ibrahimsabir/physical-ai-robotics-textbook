from sqlalchemy import Column, String, DateTime, Integer, ForeignKey
from sqlalchemy.sql import func
from .user import Base
from sqlalchemy import ForeignKey

class ChatSession(Base):
    __tablename__ = "chat_sessions"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), nullable=True)  # Optional for anonymous users
    textbook_id = Column(String, ForeignKey("textbooks.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())