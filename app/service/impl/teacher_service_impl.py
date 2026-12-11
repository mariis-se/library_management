from sqlalchemy.orm import Session

from app.entity import Teacher
from app.repository import TeacherRepository, GroupRepository

class TeacherServiceImpl:

    def __init__(self, db: Session):
        self.db = db
        self.repository = TeacherRepository(db)
        self.group_repository = GroupRepository(db)

    def find_all(self):
        return self.repository.find_all()

    def find_by_id(self, teacher_id: int):
        return self.repository.find_by_id(teacher_id)

    def find_by_name(self, name: str):
        return self.repository.find_by_name(name)

    def find_by_experience(self, min_years: int):
        return self.repository.find_by_experience(min_years)

    def save(self, teacher: Teacher):
        try:
            existing = self.repository.find_by_email(
                teacher.email
            )

            if existing is not None and existing.id != teacher.id:
                raise ValueError(
                    "Преподаватель с такой почтой уже существует"
                )

            result = self.repository.save(teacher)

            self.db.commit()
            self.db.refresh(result)

            return result

        except Exception:
            self.db.rollback()
            raise

    def delete_by_id(self, teacher_id: int):
        try:
            groups = self.group_repository.find_by_teacher_id(
                teacher_id
            )

            if groups:
                raise ValueError(
                    "Нельзя удалить преподавателя с учебными группами"
                )

            self.repository.delete_by_id(teacher_id)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise