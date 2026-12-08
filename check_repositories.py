from app.config.database import SessionLocal

from app.entity import Teacher

from app.repository import (
    StudentRepository,
    TeacherRepository,
    GroupRepository,
    SubscriptionRepository,
    LessonRepository
)


with SessionLocal() as db:

    student_repo = StudentRepository(db)
    teacher_repo = TeacherRepository(db)
    group_repo = GroupRepository(db)
    subscription_repo = SubscriptionRepository(db)
    lesson_repo = LessonRepository(db)

    print("Ученики:", len(student_repo.find_all()))
    print("Преподаватели:", len(teacher_repo.find_all()))
    print("Группы:", len(group_repo.find_all()))
    print("Абонементы:", len(subscription_repo.find_all()))
    print("Занятия:", len(lesson_repo.find_all()))

    try:
        # Добавление преподавателя
        teacher = Teacher(
            first_name="Анна",
            last_name="Иванова",
            email="repository_test@school.example",
            experience_years=5
        )

        teacher_repo.save(teacher)

        teacher_id = teacher.id
        print("\nСоздан преподаватель. ID:", teacher_id)

        # Поиск преподавателя
        found = teacher_repo.find_by_id(teacher_id)

        assert found is not None
        print("Найден:", found.first_name, found.last_name)

        # Изменение данных
        found.experience_years = 6
        teacher_repo.save(found)

        print("Новый опыт работы:", found.experience_years)

        # Удаление преподавателя
        teacher_repo.delete_by_id(teacher_id)

        assert teacher_repo.find_by_id(teacher_id) is None
        print("Преподаватель удалён")

        print("\nВсе CRUD-операции выполнены успешно!")

    finally:
        db.rollback()