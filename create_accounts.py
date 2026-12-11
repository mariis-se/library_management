from getpass import getpass

from app.config.database import SessionLocal
from app.entity import Student
from app.repository import StudentRepository
from app.security.security import hash_password


def create_accounts():

    admin_password = getpass("Пароль администратора: ")
    student_password = getpass("Пароль ученика: ")

    if len(admin_password) < 8 or len(student_password) < 8:
        raise ValueError("Пароли должны содержать минимум 8 символов")

    with SessionLocal() as db:

        repository = StudentRepository(db)

        try:

            # Создание администратора
            admin = repository.find_by_email(
                "admin@example.com"
            )

            if admin is None:

                admin = Student(
                    first_name="Admin",
                    last_name="School",
                    email="admin@example.com",
                    password=hash_password(admin_password),
                    english_level="C2",
                    role="ADMIN",
                    group_id=None
                )

            else:
                admin.password = hash_password(admin_password)
                admin.role = "ADMIN"

            repository.save(admin)

            # Настройка существующего ученика
            student = repository.find_by_email(
                "maria@example.com"
            )

            if student is None:
                raise ValueError("Тестовый ученик не найден")

            student.password = hash_password(student_password)
            student.role = "STUDENT"

            repository.save(student)

            db.commit()

            print("Администратор успешно настроен!")
            print("Учётная запись ученика успешно настроена!")

        except Exception:
            db.rollback()
            raise


if __name__ == "__main__":
    create_accounts()