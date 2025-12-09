from sqlalchemy import Column, String, DateTime, Enum as SQLEnum
from sqlalchemy.sql import func
from .user import Base
from sqlalchemy import ForeignKey
from typing import Optional
import enum

class HardwareAvailability(str, enum.Enum):
    none = "none"
    basic = "basic"
    advanced = "advanced"
    professional = "professional"

class ProgrammingSkillLevel(str, enum.Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"
    expert = "expert"

class GPUOwnership(str, enum.Enum):
    none = "none"
    consumer = "consumer"
    professional = "professional"
    datacenter = "datacenter"

class RoboticsFamiliarity(str, enum.Enum):
    none = "none"
    basic = "basic"
    intermediate = "intermediate"
    advanced = "advanced"

class LearningPace(str, enum.Enum):
    slow = "slow"
    normal = "normal"
    fast = "fast"

class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), unique=True, nullable=False)
    hardware_availability = Column(SQLEnum(HardwareAvailability), nullable=False)
    programming_skill_level = Column(SQLEnum(ProgrammingSkillLevel), nullable=False)
    gpu_ownership = Column(SQLEnum(GPUOwnership), nullable=False)
    robotics_familiarity = Column(SQLEnum(RoboticsFamiliarity), nullable=False)
    learning_pace = Column(SQLEnum(LearningPace), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())