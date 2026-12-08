from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entity import Subscription, SubscriptionStatus
from app.repository.base_repository import BaseRepository


class SubscriptionRepository(BaseRepository):

    def __init__(self, db: Session):
        super().__init__(db, Subscription)

    def find_by_student_id(self, student_id: int):
        query = select(Subscription).where(
            Subscription.student_id == student_id
        )
        return list(self.db.scalars(query).all())

    def find_by_status(self, status: SubscriptionStatus):
        query = select(Subscription).where(
            Subscription.status == status
        )
        return list(self.db.scalars(query).all())

    def find_active(self):
        today = date.today()

        query = select(Subscription).where(
            Subscription.status == SubscriptionStatus.ACTIVE,
            Subscription.start_date <= today,
            Subscription.end_date >= today,
            Subscription.remaining_lessons > 0
        )

        return list(self.db.scalars(query).all())

    def find_expired(self):
        query = select(Subscription).where(
            Subscription.end_date < date.today(),
            Subscription.status == SubscriptionStatus.ACTIVE
        )

        return list(self.db.scalars(query).all())