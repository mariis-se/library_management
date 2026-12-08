from datetime import date, datetime, time, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entity import Lesson, LessonStatus
from app.repository.base_repository import BaseRepository


class LessonRepository(BaseRepository):

    def __init__(self, db: Session):
        super().__init__(db, Lesson)

    def find_by_group_id(self, group_id: int):
        query = (
            select(Lesson)
            .where(Lesson.group_id == group_id)
            .order_by(Lesson.start_time)
        )

        return list(self.db.scalars(query).all())

    def find_by_status(self, status: LessonStatus):
        query = select(Lesson).where(
            Lesson.status == status
        )

        return list(self.db.scalars(query).all())

    def find_upcoming(self):
        query = (
            select(Lesson)
            .where(
                Lesson.start_time >= datetime.now(),
                Lesson.status == LessonStatus.SCHEDULED
            )
            .order_by(Lesson.start_time)
        )

        return list(self.db.scalars(query).all())

    def find_by_date(self, lesson_date: date):
        start = datetime.combine(
            lesson_date, time.min
        )
        end = start + timedelta(days=1)

        query = (
            select(Lesson)
            .where(
                Lesson.start_time >= start,
                Lesson.start_time < end
            )
            .order_by(Lesson.start_time)
        )

        return list(self.db.scalars(query).all())