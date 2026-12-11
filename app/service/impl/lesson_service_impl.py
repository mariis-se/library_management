from datetime import date

from sqlalchemy.orm import Session

from app.entity import Lesson, LessonStatus

from app.repository import (
    LessonRepository,
    GroupRepository
)


class LessonServiceImpl:

    def __init__(self, db: Session):
        self.db = db
        self.repository = LessonRepository(db)
        self.group_repository = GroupRepository(db)

    def find_all(self):
        return self.repository.find_all()

    def find_by_id(self, lesson_id: int):
        return self.repository.find_by_id(lesson_id)

    def find_by_group_id(self, group_id: int):
        return self.repository.find_by_group_id(group_id)

    def find_by_date(self, lesson_date: date):
        return self.repository.find_by_date(lesson_date)

    def find_by_status(self, status: LessonStatus):
        return self.repository.find_by_status(status)

    def find_upcoming(self):
        return self.repository.find_upcoming()

    def save(self, lesson: Lesson):
        try:
            group = self.group_repository.find_by_id(
                lesson.group_id
            )

            if group is None:
                raise ValueError("Учебная группа не найдена")

            if lesson.duration_minutes <= 0:
                raise ValueError(
                    "Продолжительность должна быть больше нуля"
                )

            result = self.repository.save(lesson)

            self.db.commit()
            self.db.refresh(result)

            return result

        except Exception:
            self.db.rollback()
            raise

    def delete_by_id(self, lesson_id: int):
        try:
            self.repository.delete_by_id(lesson_id)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise