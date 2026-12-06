from datetime import date, datetime
from decimal import Decimal
from app.config.base import Base
from app.entity import (
    Student,
    Teacher,
    Group,
    Subscription,
    SubscriptionStatus,
    Lesson,
    LessonStatus
)


teacher = Teacher(
    first_name="Анна",
    last_name="Иванова",
    email="teacher@school.com",
    qualification="CELTA",
    experience_years=5
)

group = Group(
    name="English B1",
    english_level="B1",
    lesson_type="GROUP",
    max_students=8,
    classroom="101",
    teacher=teacher
)

student = Student(
    first_name="Мария",
    last_name="Петрова",
    email="student@school.com",
    password="test_placeholder",
    english_level="B1",
    group=group
)

subscription = Subscription(
    name="8 занятий",
    price=Decimal("6400.00"),
    total_lessons=8,
    remaining_lessons=5,
    start_date=date(2026, 12, 1),
    end_date=date(2026, 12, 31),
    status=SubscriptionStatus.ACTIVE,
    student=student
)

lesson = Lesson(
    topic="Present Perfect",
    start_time=datetime(2026, 12, 10, 18, 0),
    duration_minutes=90,
    status=LessonStatus.SCHEDULED,
    group=group
)

print("Ученик:", student.first_name, student.last_name)
print("Группа:", student.group.name)
print("Уровень английского:", student.english_level)
print("Преподаватель:", group.teacher.first_name, group.teacher.last_name)

print("\nАбонемент:", subscription.name)
print("Стоимость:", subscription.price)
print("Осталось занятий:", subscription.remaining_lessons)
print("Статус:", subscription.status.value)

print("\nЗанятие:", lesson.topic)
print("Время начала:", lesson.start_time)
print("Продолжительность:", lesson.duration_minutes)

print("\nТаблицы:")
for table in Base.metadata.tables:
    print(table)


from app.service import StudentService, SubscriptionService

print("\nStudentService methods:")
print(sorted(StudentService.__abstractmethods__))

print("\nSubscriptionService methods:")
print(sorted(SubscriptionService.__abstractmethods__))