from sqlalchemy import text
from app.config.database import engine


with engine.connect() as connection:
    result = connection.execute(
        text("SELECT current_database()")
    )

    print("Подключение успешно!")
    print("База данных:", result.scalar())