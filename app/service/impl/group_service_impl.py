from sqlalchemy.orm import Session

from app.entity import Group

from app.repository import (
    GroupRepository,
    TeacherRepository,
    StudentRepository,
    LessonRepository
)

class GroupServiceImpl:

    def __init__(self, db: Session):
        self.db = db

        self.repository = GroupRepository(db)
        self.teacher_repository = TeacherRepository(db)
        self.student_repository = StudentRepository(db)
        self.lesson_repository = LessonRepository(db)

    def find_all(self):
        return self.repository.find_all()

    def find_by_id(self, group_id: int):
        return self.repository.find_by_id(group_id)

    def find_available(self):
        return self.repository.find_available_groups()

    def find_by_english_level(self, level: str):
        return self.repository.find_by_english_level(level)

    def find_by_teacher_id(self, teacher_id: int):
        return self.repository.find_by_teacher_id(teacher_id)

    def save(self, group: Group):
        try:
            teacher = self.teacher_repository.find_by_id(
                group.teacher_id
            )

            if teacher is None:
                raise ValueError("Преподаватель не найден")

            if group.max_students <= 0:
                raise ValueError(
                    "Количество мест должно быть больше нуля"
                )

            if group.lesson_type == "INDIVIDUAL":
                if group.max_students != 1:
                    raise ValueError(
                        "Индивидуальная группа должна иметь одно место"
                    )

            if group.id is not None:

                students = self.student_repository.find_by_group_id(
                    group.id
                )

                if len(students) > group.max_students:
                    raise ValueError(
                        "В группе уже больше учеников, чем указано мест"
                    )

                for student in students:
                    if student.english_level != group.english_level:
                        raise ValueError(
                            "Уровень группы не соответствует уровню учеников"
                        )

            result = self.repository.save(group)

            self.db.commit()
            self.db.refresh(result)

            return result

        except Exception:
            self.db.rollback()
            raise

    def delete_by_id(self, group_id: int):
        try:
            students = self.student_repository.find_by_group_id(
                group_id
            )

            lessons = self.lesson_repository.find_by_group_id(
                group_id
            )

            if students:
                raise ValueError(
                    "Нельзя удалить группу, в которой есть ученики"
                )

            if lessons:
                raise ValueError(
                    "Нельзя удалить группу с занятиями"
                )

            self.repository.delete_by_id(group_id)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise