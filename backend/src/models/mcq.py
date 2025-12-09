from sqlalchemy import Column, String, Text, DateTime, Integer, ForeignKey
from sqlalchemy.sql import func
from .user import Base
from sqlalchemy.dialects.postgresql import JSONB

class MCQ(Base):
    __tablename__ = "mcqs"

    id = Column(String, primary_key=True, index=True)
    chapter_id = Column(String, ForeignKey("chapters.id"), nullable=False)
    question = Column(Text, nullable=False)
    options = Column(JSONB)  # Array of strings
    correct_answer = Column(String, nullable=False)
    explanation = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())