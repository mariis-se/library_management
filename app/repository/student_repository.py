from sqlalchemy import select, or_
from sqlalchemy.orm import Session

from app.entity import Student
from app.repository.base_repository import BaseRepository


class StudentRepository(BaseRepository):

    def __init__(self, db: Session):
        super().__init__(db, Student)

    def find_by_email(self, email: str):
        query = select(Student).where(
            Student.email == email
        )
        return self.db.scalars(query).first()

    def find_by_name(self, name: str):
        query = select(Student).where(
            or_(
                Student.first_name.ilike(f"%{name}%"),
                Student.last_name.ilike(f"%{name}%")
            )
        )
        return list(self.db.scalars(query).all())

    def find_by_group_id(self, group_id: int):
        query = select(Student).where(
            Student.group_id == group_id
        )
        return list(self.db.scalars(query).all())

    def find_by_english_level(self, level: str):
        query = select(Student).where(
            Student.english_level == level
        )
        return list(self.db.scalars(query).all())