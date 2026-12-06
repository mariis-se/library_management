from abc import ABC, abstractmethod
from app.entity import Student


class StudentService(ABC):

    @abstractmethod
    def find_all(self) -> list[Student]:
        pass

    @abstractmethod
    def find_by_id(self, student_id: int) -> Student | None:
        pass

    @abstractmethod
    def save(self, student: Student) -> Student:
        pass

    @abstractmethod
    def delete_by_id(self, student_id: int) -> None:
        pass

    @abstractmethod
    def find_by_email(self, email: str) -> Student | None:
        pass

    @abstractmethod
    def find_by_group_id(self, group_id: int) -> list[Student]:
        pass