from sqlalchemy.orm import Session

from app.entity import Student
from app.repository import StudentRepository, GroupRepository
from app.service.student_service import StudentService


class StudentServiceImpl(StudentService):

    def __init__(self, db: Session):
        self.db = db
        self.student_repository = StudentRepository(db)
        self.group_repository = GroupRepository(db)

    def find_all(self) -> list[Student]:
        return [
            student
            for student in self.student_repository.find_all()
            if student.role == "STUDENT"
        ]

    def find_by_id(self, student_id: int) -> Student | None:
        student = self.student_repository.find_by_id(student_id)

        if student is None or student.role != "STUDENT":
            return None

        return student

    def find_by_email(self, email: str) -> Student | None:
        student = self.student_repository.find_by_email(email)

        if student is None or student.role != "STUDENT":
            return None

        return student

    def find_by_group_id(self, group_id: int) -> list[Student]:
        return [
            student
            for student in self.student_repository.find_by_group_id(group_id)
            if student.role == "STUDENT"
        ]

    def find_by_name(self, name: str) -> list[Student]:
        return [
            student
            for student in self.student_repository.find_by_name(name)
            if student.role == "STUDENT"
        ]

    def save(self, student: Student) -> Student:
        try:
            existing = self.student_repository.find_by_email(
                student.email
            )

            if existing is not None and existing.id != student.id:
                raise ValueError(
                    "Ученик с такой почтой уже существует"
                )

            if student.group_id is not None:
                group = self.group_repository.find_by_id(
                    student.group_id
                )

                if group is None:
                    raise ValueError("Группа не найдена")

                if student.english_level != group.english_level:
                    raise ValueError(
                        "Уровень ученика не соответствует уровню группы"
                    )

                students = self.student_repository.find_by_group_id(
                    group.id
                )

                other_students = [
                    s for s in students if s.id != student.id
                ]

                if len(other_students) >= group.max_students:
                    raise ValueError("В группе нет свободных мест")

            result = self.student_repository.save(student)

            self.db.commit()
            self.db.refresh(result)

            return result

        except Exception:
            self.db.rollback()
            raise

    def delete_by_id(self, student_id: int) -> None:
        try:
            student = self.student_repository.find_by_id(student_id)

            if student is None:
                raise ValueError("Ученик не найден")

            if student.subscriptions:
                raise ValueError(
                    "Нельзя удалить ученика с абонементами"
                )

            self.student_repository.delete_by_id(student_id)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise