from app.config.database import SessionLocal

from app.entity import SubscriptionStatus

from app.repository import (
    GroupRepository,
    LessonRepository
)

from app.service.impl import (
    StudentServiceImpl,
    SubscriptionServiceImpl
)


with SessionLocal() as db:

    student_service = StudentServiceImpl(db)
    subscription_service = SubscriptionServiceImpl(db)

    group_repo = GroupRepository(db)
    lesson_repo = LessonRepository(db)

    # 1. Получение всех учеников

    print("\n1. СПИСОК УЧЕНИКОВ")

    for student in student_service.find_all():
        print(
            student.first_name,
            student.last_name,
            student.english_level
        )

    # 2. Поиск ученика по email

    print("\n2. ПОИСК ПО EMAIL")

    student = student_service.find_by_email(
        "maria@school.example"
    )

    if student:
        print("Найдена:", student.first_name, student.last_name)

    # 3. Поиск свободных групп

    print("\n3. ГРУППЫ СО СВОБОДНЫМИ МЕСТАМИ")

    for group in group_repo.find_available_groups():

        count = group_repo.count_students(group.id)

        print(
            group.name,
            "- свободно мест:",
            group.max_students - count
        )

    # 4. Получение действующих абонементов

    print("\n4. ДЕЙСТВУЮЩИЕ АБОНЕМЕНТЫ")

    active = subscription_service.find_active()

    for subscription in active:
        print(
            subscription.student.first_name,
            subscription.remaining_lessons,
            "занятий осталось"
        )

    print("Всего действующих:", len(active))

    # 5. Обновление просроченных абонементов

    print("\n5. ОБНОВЛЕНИЕ ПРОСРОЧЕННЫХ АБОНЕМЕНТОВ")

    updated = subscription_service.update_expired_subscriptions()

    print("Обновлено:", updated)

    # 6. Проверка списания занятия

    print("\n6. СПИСАНИЕ ЗАНЯТИЯ")

    if student:

        subscriptions = subscription_service.find_by_student_id(
            student.id
        )

        if subscriptions:

            subscription = subscriptions[0]

            before = subscription.remaining_lessons

            print("До списания:", before)

            try:

                result = subscription_service.use_lesson(
                    subscription.id
                )

                print("После списания:", result.remaining_lessons)
                print("Статус:", result.status.value)

                assert result.remaining_lessons == before - 1

                print("Списание выполнено правильно!")

            except ValueError as error:
                print("Ошибка:", error)

    # 7. Попытка списания с просроченного абонемента

    print("\n7. ПРОВЕРКА ЗАЩИТЫ ОТ НЕВЕРНОГО СПИСАНИЯ")

    expired = [
        subscription
        for subscription in subscription_service.find_all()
        if subscription.status == SubscriptionStatus.EXPIRED
    ]

    if expired:

        try:
            subscription_service.use_lesson(expired[0].id)

        except ValueError as error:
            print("Ожидаемая ошибка:", error)

        else:
            raise AssertionError(
                "Система разрешила списание с просроченного абонемента"
            )

    # 8. Получение расписания

    print("\n8. ПРЕДСТОЯЩИЕ ЗАНЯТИЯ")

    for lesson in lesson_repo.find_upcoming():
        print(
            lesson.topic,
            lesson.group.name,
            lesson.start_time
        )

    print("\nПроверка бизнес-логики завершена!")
    