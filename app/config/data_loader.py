from datetime import date, datetime, timedelta
from decimal import Decimal

from app.config.database import SessionLocal

from app.entity import (
    Teacher,
    Group,
    Student,
    Subscription,
    SubscriptionStatus,
    Lesson,
    LessonStatus
)

from app.repository import (
    TeacherRepository,
    GroupRepository,
    StudentRepository,
    SubscriptionRepository,
    LessonRepository
)


def load_data():

    with SessionLocal() as db:

        teacher_repo = TeacherRepository(db)
        group_repo = GroupRepository(db)
        student_repo = StudentRepository(db)
        subscription_repo = SubscriptionRepository(db)
        lesson_repo = LessonRepository(db)

        # Проверяем, что база ещё не заполнена
        repositories = [
            teacher_repo,
            group_repo,
            student_repo,
            subscription_repo,
            lesson_repo
        ]

        if any(repo.find_all() for repo in repositories):
            print("В базе уже есть данные. Загрузка отменена.")
            return

        try:

            # 1. Создание преподавателей

            teacher1 = Teacher(
                first_name="Анна",
                last_name="Иванова",
                email="anna@school.example",
                qualification="CELTA",
                experience_years=5
            )

            teacher2 = Teacher(
                first_name="Елена",
                last_name="Соколова",
                email="elena@school.example",
                qualification="DELTA",
                experience_years=8
            )

            teacher3 = Teacher(
                first_name="Михаил",
                last_name="Кузнецов",
                email="mikhail@school.example",
                qualification="TESOL",
                experience_years=3
            )

            teachers = [teacher1, teacher2, teacher3]

            for teacher in teachers:
                teacher_repo.save(teacher)

            # 2. Создание учебных групп

            group1 = Group(
                name="English A2",
                english_level="A2",
                lesson_type="GROUP",
                max_students=8,
                classroom="101",
                teacher_id=teacher1.id
            )

            group2 = Group(
                name="English B1",
                english_level="B1",
                lesson_type="GROUP",
                max_students=8,
                classroom="102",
                teacher_id=teacher2.id
            )

            group3 = Group(
                name="English B2",
                english_level="B2",
                lesson_type="INDIVIDUAL",
                max_students=1,
                classroom="103",
                teacher_id=teacher3.id
            )

            groups = [group1, group2, group3]

            for group in groups:
                group_repo.save(group)

            # 3. Создание учеников

            student_data = [
                ("Мария", "Петрова", "maria", group1),
                ("Александр", "Смирнов", "alex", group1),
                ("Ольга", "Волкова", "olga", group2),
                ("Дмитрий", "Орлов", "dmitry", group2),
                ("Алина", "Морозова", "alina", group2),
                ("Артём", "Попов", "artem", group3)
            ]

            students = []

            for first_name, last_name, email, group in student_data:

                student = Student(
                    first_name=first_name,
                    last_name=last_name,
                    email=f"{email}@school.example",
                    password="DISABLED_TEST_ACCOUNT",
                    english_level=group.english_level,
                    group_id=group.id
                )

                student_repo.save(student)
                students.append(student)

            # 4. Создание абонементов

            today = date.today()

            subscription_data = [
                (8, 8, -5, 25, SubscriptionStatus.ACTIVE),
                (8, 5, -10, 20, SubscriptionStatus.ACTIVE),
                (12, 7, -15, 15, SubscriptionStatus.ACTIVE),
                (8, 0, -20, 10, SubscriptionStatus.COMPLETED),
                (8, 3, -40, -10, SubscriptionStatus.ACTIVE),
                (4, 1, -10, 20, SubscriptionStatus.ACTIVE)
            ]

            for student, data in zip(students, subscription_data):

                total, remaining, start, end, status = data

                lesson_price = (
                    Decimal("1800.00")
                    if student.group_id == group3.id
                    else Decimal("800.00")
                )

                subscription = Subscription(
                    name=f"Абонемент на {total} занятий",
                    price=lesson_price * total,
                    total_lessons=total,
                    remaining_lessons=remaining,
                    start_date=today + timedelta(days=start),
                    end_date=today + timedelta(days=end),
                    status=status,
                    student_id=student.id
                )

                subscription_repo.save(subscription)

            # 5. Создание расписания занятий

            lesson_data = [
                ("Past Simple", group1, -1, 16, LessonStatus.COMPLETED),
                ("Present Simple", group1, 1, 16, LessonStatus.SCHEDULED),
                ("Present Perfect", group2, 1, 18, LessonStatus.SCHEDULED),
                ("Modal Verbs", group2, 3, 18, LessonStatus.SCHEDULED),
                ("Advanced Vocabulary", group3, 2, 17, LessonStatus.SCHEDULED),
                ("Conditionals", group3, 4, 17, LessonStatus.SCHEDULED)
            ]

            for topic, group, day, hour, status in lesson_data:

                start_time = (
                    datetime.now() + timedelta(days=day)
                ).replace(
                    hour=hour,
                    minute=0,
                    second=0,
                    microsecond=0
                )

                lesson = Lesson(
                    topic=topic,
                    start_time=start_time,
                    duration_minutes=90,
                    status=status,
                    group_id=group.id
                )

                lesson_repo.save(lesson)

            # Сохранение всех данных

            db.commit()

            print("Тестовые данные успешно загружены!")
            print("Преподавателей: 3")
            print("Групп: 3")
            print("Учеников: 6")
            print("Абонементов: 6")
            print("Занятий: 6")

        except Exception:
            db.rollback()
            raise


if __name__ == "__main__":
    load_data()