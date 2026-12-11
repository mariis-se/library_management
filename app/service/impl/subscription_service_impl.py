from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entity import Subscription, SubscriptionStatus
from app.repository import SubscriptionRepository, StudentRepository
from app.service.subscription_service import SubscriptionService


class SubscriptionServiceImpl(SubscriptionService):

    def __init__(self, db: Session):
        self.db = db
        self.subscription_repository = SubscriptionRepository(db)
        self.student_repository = StudentRepository(db)

    def find_all(self) -> list[Subscription]:
        return self.subscription_repository.find_all()

    def find_by_id(
        self, subscription_id: int
    ) -> Subscription | None:
        return self.subscription_repository.find_by_id(subscription_id)

    def find_by_student_id(
        self, student_id: int
    ) -> list[Subscription]:
        return self.subscription_repository.find_by_student_id(
            student_id
        )

    def find_active(self) -> list[Subscription]:
        return self.subscription_repository.find_active()

    def save(self, subscription: Subscription) -> Subscription:
        try:
            student = self.student_repository.find_by_id(
                subscription.student_id
            )

            if student is None or student.role != "STUDENT":
                raise ValueError("Ученик не найден")

            if subscription.price < 0:
                raise ValueError("Стоимость не может быть отрицательной")

            if subscription.total_lessons <= 0:
                raise ValueError("Количество занятий должно быть больше нуля")

            if not 0 <= subscription.remaining_lessons <= subscription.total_lessons:
                raise ValueError("Некорректное количество оставшихся занятий")

            if subscription.end_date < subscription.start_date:
                raise ValueError("Некорректный срок действия абонемента")

            result = self.subscription_repository.save(subscription)

            self.db.commit()
            self.db.refresh(result)

            return result

        except Exception:
            self.db.rollback()
            raise

    def delete_by_id(self, subscription_id: int) -> None:
        try:
            subscription = self.subscription_repository.find_by_id(
                subscription_id
            )

            if subscription is None:
                raise ValueError("Абонемент не найден")

            self.subscription_repository.delete_by_id(subscription_id)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise

    def use_lesson(self, subscription_id: int) -> Subscription:
        try:
            query = (
                select(Subscription)
                .where(Subscription.id == subscription_id)
                .with_for_update()
            )

            subscription = self.db.scalars(query).first()

            if subscription is None:
                raise ValueError("Абонемент не найден")

            if subscription.status != SubscriptionStatus.ACTIVE:
                raise ValueError("Абонемент не активен")

            today = date.today()

            if today < subscription.start_date:
                raise ValueError("Абонемент ещё не начал действовать")

            if today > subscription.end_date:
                raise ValueError("Срок действия абонемента истёк")

            if subscription.remaining_lessons <= 0:
                raise ValueError("В абонементе не осталось занятий")

            subscription.remaining_lessons -= 1

            if subscription.remaining_lessons == 0:
                subscription.status = SubscriptionStatus.COMPLETED

            result = self.subscription_repository.save(subscription)

            self.db.commit()
            self.db.refresh(result)

            return result

        except Exception:
            self.db.rollback()
            raise

    def update_expired_subscriptions(self) -> int:
        try:
            subscriptions = self.subscription_repository.find_expired()

            for subscription in subscriptions:
                subscription.status = SubscriptionStatus.EXPIRED
                self.subscription_repository.save(subscription)

            self.db.commit()

            return len(subscriptions)

        except Exception:
            self.db.rollback()
            raise