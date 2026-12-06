from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from app.config.base import Base


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    phone = Column(String(30))
    qualification = Column(Text)
    experience_years = Column(Integer, default=0)

    groups = relationship("Group", back_populates="teacher")