from sqlalchemy import select, or_
from sqlalchemy.orm import Session

from app.entity import Teacher
from app.repository.base_repository import BaseRepository


class TeacherRepository(BaseRepository):

    def __init__(self, db: Session):
        super().__init__(db, Teacher)

    def find_by_email(self, email: str):
        query = select(Teacher).where(
            Teacher.email == email
        )
        return self.db.scalars(query).first()

    def find_by_name(self, name: str):
        query = select(Teacher).where(
            or_(
                Teacher.first_name.ilike(f"%{name}%"),
                Teacher.last_name.ilike(f"%{name}%")
            )
        )
        return list(self.db.scalars(query).all())

    def find_by_experience(self, min_years: int):
        query = select(Teacher).where(
            Teacher.experience_years >= min_years
        )
        return list(self.db.scalars(query).all())