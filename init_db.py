from app.config.base import Base
from app.config.database import engine
import app.entity


def init_db():
    Base.metadata.create_all(bind=engine)
    print("Все таблицы успешно созданы!")


if __name__ == "__main__":
    init_db()