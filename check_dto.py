from datetime import date, timedelta
from decimal import Decimal

from pydantic import ValidationError

from app.dto import (
    CreateStudentDTO,
    CreateTeacherDTO,
    CreateGroupDTO,
    CreateSubscriptionDTO,
    CreateLessonDTO,
    StudentDTO
)

from app.config.database import SessionLocal
from app.repository import StudentRepository


# 1. Создание корректного DTO ученика

print("\n1. ПРОВЕРКА КОРРЕКТНЫХ ДАННЫХ")

student = CreateStudentDTO(
    first_name="Анна",
    last_name="Смирнова",
    email="anna@gmail.com",
    english_level="B1",
    group_id=1
)

print(student.model_dump())


# 2. Проверка неправильной электронной почты

print("\n2. ПРОВЕРКА EMAIL")

try:

    CreateStudentDTO(
        first_name="Анна",
        last_name="Смирнова",
        email="incorrect_email",
        english_level="B1"
    )

except ValidationError as error:
    print("Ожидаемая ошибка:")
    print(error.errors()[0]["msg"])

else:
    raise AssertionError("Некорректный email был принят")


# 3. Проверка отрицательной стоимости абонемента

print("\n3. ПРОВЕРКА СТОИМОСТИ АБОНЕМЕНТА")

try:

    CreateSubscriptionDTO(
        name="8 занятий",
        price=Decimal("-6400.00"),
        total_lessons=8,
        start_date=date.today(),
        end_date=date.today() + timedelta(days=30),
        student_id=1
    )

except ValidationError as error:
    print("Ожидаемая ошибка:")
    print(error.errors()[0]["msg"])

else:
    raise AssertionError("Отрицательная стоимость была принята")


# 4. Проверка индивидуальной группы

print("\n4. ПРОВЕРКА РАЗМЕРА ГРУППЫ")

try:

    CreateGroupDTO(
        name="English B2",
        english_level="B2",
        lesson_type="INDIVIDUAL",
        max_students=8,
        teacher_id=1
    )

except ValidationError as error:
    print("Ожидаемая ошибка:")
    print(error.errors()[0]["msg"])

else:
    raise AssertionError("Некорректный размер группы был принят")


# 5. Проверка преобразования Entity в DTO

print("\n5. ПРЕОБРАЗОВАНИЕ ENTITY В DTO")

with SessionLocal() as db:

    repository = StudentRepository(db)

    students = repository.find_all()

    if students:

        student_entity = students[0]

        student_dto = StudentDTO.model_validate(
            student_entity
        )

        print(student_dto.model_dump())

        assert "password" not in student_dto.model_dump()

        print("Пароль не передаётся клиенту!")


print("\nПроверка DTO завершена!")