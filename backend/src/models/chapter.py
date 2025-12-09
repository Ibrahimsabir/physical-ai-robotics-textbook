from sqlalchemy import Column, String, Text, DateTime, Integer, ForeignKey
from sqlalchemy.sql import func
from .user import Base
from sqlalchemy.dialects.postgresql import JSONB

class Chapter(Base):
    __tablename__ = "chapters"

    id = Column(String, primary_key=True, index=True)
    textbook_id = Column(String, ForeignKey("textbooks.id"), nullable=False)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    learning_outcomes = Column(JSONB)  # Array of strings
    chapter_number = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())