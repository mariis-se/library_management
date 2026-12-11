from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.config.base import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    phone = Column(String(30))
    password = Column(String(255), nullable=False)
    english_level = Column(String(10), nullable=False)
    created_at = Column(DateTime, default=datetime.now)

    role = Column(
        String(20),
        nullable=False,
        default="STUDENT",
        server_default="STUDENT"
    )

    group_id = Column(Integer, ForeignKey("groups.id"))

    group = relationship("Group", back_populates="students")
    subscriptions = relationship("Subscription", back_populates="student")