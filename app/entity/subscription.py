from enum import Enum
from sqlalchemy import Column, Integer, String, Date, Numeric
from sqlalchemy import ForeignKey, CheckConstraint
from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import relationship
from app.config.base import Base


class SubscriptionStatus(str, Enum):
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class Subscription(Base):
    __tablename__ = "subscriptions"

    __table_args__ = (
        CheckConstraint("price >= 0"),
        CheckConstraint("total_lessons > 0"),
        CheckConstraint("remaining_lessons >= 0"),
        CheckConstraint("remaining_lessons <= total_lessons"),
        CheckConstraint("end_date >= start_date"),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)

    total_lessons = Column(Integer, nullable=False)
    remaining_lessons = Column(Integer, nullable=False)

    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)

    status = Column(
        SQLEnum(SubscriptionStatus),
        default=SubscriptionStatus.ACTIVE,
        nullable=False
    )

    student_id = Column(
        Integer, ForeignKey("students.id"), nullable=False
    )

    student = relationship("Student", back_populates="subscriptions")