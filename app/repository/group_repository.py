from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.entity import Group, Student
from app.repository.base_repository import BaseRepository


class GroupRepository(BaseRepository):

    def __init__(self, db: Session):
        super().__init__(db, Group)

    def find_by_teacher_id(self, teacher_id: int):
        query = select(Group).where(
            Group.teacher_id == teacher_id
        )
        return list(self.db.scalars(query).all())

    def find_by_english_level(self, level: str):
        query = select(Group).where(
            Group.english_level == level
        )
        return list(self.db.scalars(query).all())

    def find_by_lesson_type(self, lesson_type: str):
        query = select(Group).where(
            Group.lesson_type == lesson_type
        )
        return list(self.db.scalars(query).all())

    def count_students(self, group_id: int):
        query = select(func.count(Student.id)).where(
            Student.group_id == group_id
        )
        return self.db.scalar(query)

    def find_available_groups(self):
        student_count = (
            select(func.count(Student.id))
            .where(Student.group_id == Group.id)
            .correlate(Group)
            .scalar_subquery()
        )

        query = select(Group).where(
            student_count < Group.max_students
        )

        return list(self.db.scalars(query).all())