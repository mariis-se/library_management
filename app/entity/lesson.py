from enum import Enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import relationship
from app.config.base import Base


class LessonStatus(str, Enum):
    SCHEDULED = "SCHEDULED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True, autoincrement=True)
    topic = Column(String(255), nullable=False)
    start_time = Column(DateTime, nullable=False)
    duration_minutes = Column(Integer, default=90)

    status = Column(
        SQLEnum(LessonStatus),
        default=LessonStatus.SCHEDULED,
        nullable=False
    )

    group_id = Column(
        Integer, ForeignKey("groups.id"), nullable=False
    )

    group = relationship("Group", back_populates="lessons")