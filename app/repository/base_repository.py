from sqlalchemy import select
from sqlalchemy.orm import Session


class BaseRepository:

    def __init__(self, db: Session, model):
        self.db = db
        self.model = model

    def find_all(self):
        query = select(self.model)
        return list(self.db.scalars(query).all())

    def find_by_id(self, entity_id: int):
        return self.db.get(self.model, entity_id)

    def save(self, entity):
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity

    def delete_by_id(self, entity_id: int):
        entity = self.find_by_id(entity_id)

        if entity is not None:
            self.db.delete(entity)
            self.db.flush()