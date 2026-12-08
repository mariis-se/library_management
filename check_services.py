from app.config.database import SessionLocal

from app.service.impl import (
    StudentServiceImpl,
    SubscriptionServiceImpl
)


with SessionLocal() as db:

    student_service = StudentServiceImpl(db)
    subscription_service = SubscriptionServiceImpl(db)

    students = student_service.find_all()
    subscriptions = subscription_service.find_all()
    active = subscription_service.find_active()

    print("Количество учеников:", len(students))
    print("Количество абонементов:", len(subscriptions))
    print("Активных абонементов:", len(active))

    updated = subscription_service.update_expired_subscriptions()

    print("Обновлено просроченных абонементов:", updated)

    print("\nСервисы успешно работают!")