from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.config.base import Base


class Group(Base):
    __tablename__ = "groups"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    english_level = Column(String(10), nullable=False)
    lesson_type = Column(String(30), nullable=False)
    max_students = Column(Integer, default=8)
    classroom = Column(String(30))

    teacher_id = Column(
        Integer, ForeignKey("teachers.id"), nullable=False
    )

    teacher = relationship("Teacher", back_populates="groups")
    students = relationship("Student", back_populates="group")
    lessons = relationship("Lesson", back_populates="group")