from abc import ABC, abstractmethod
from app.entity import Subscription


class SubscriptionService(ABC):

    @abstractmethod
    def find_all(self) -> list[Subscription]:
        pass

    @abstractmethod
    def find_by_id(self, subscription_id: int) -> Subscription | None:
        pass

    @abstractmethod
    def save(self, subscription: Subscription) -> Subscription:
        pass

    @abstractmethod
    def delete_by_id(self, subscription_id: int) -> None:
        pass

    @abstractmethod
    def find_by_student_id(self, student_id: int) -> list[Subscription]:
        pass

    @abstractmethod
    def find_active(self) -> list[Subscription]:
        pass

    @abstractmethod
    def use_lesson(self, subscription_id: int) -> Subscription:
        pass