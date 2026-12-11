from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.config.database import get_db
from app.entity import Subscription, SubscriptionStatus

from app.dto import (
    SubscriptionDTO,
    CreateSubscriptionDTO,
    UpdateSubscriptionDTO
)

from app.service.impl import SubscriptionServiceImpl


router = APIRouter(
    prefix="/api/subscriptions",
    tags=["Subscriptions"]
)


# Получение всех абонементов
@router.get("", response_model=list[SubscriptionDTO])
def get_all_subscriptions(
    db: Session = Depends(get_db)
):
    service = SubscriptionServiceImpl(db)
    return service.find_all()


# Получение действующих абонементов
@router.get("/active", response_model=list[SubscriptionDTO])
def get_active_subscriptions(
    db: Session = Depends(get_db)
):
    service = SubscriptionServiceImpl(db)
    return service.find_active()


# Получение абонементов конкретного ученика
@router.get(
    "/student/{student_id}",
    response_model=list[SubscriptionDTO]
)
def get_student_subscriptions(
    student_id: int,
    db: Session = Depends(get_db)
):
    service = SubscriptionServiceImpl(db)
    return service.find_by_student_id(student_id)


# Обновление просроченных абонементов
@router.post("/update-expired")
def update_expired_subscriptions(
    db: Session = Depends(get_db)
):
    service = SubscriptionServiceImpl(db)

    updated = service.update_expired_subscriptions()

    return {
        "message": "Статусы абонементов обновлены",
        "updated_count": updated
    }


# Получение абонемента по ID
@router.get(
    "/{subscription_id}",
    response_model=SubscriptionDTO
)
def get_subscription(
    subscription_id: int,
    db: Session = Depends(get_db)
):
    service = SubscriptionServiceImpl(db)

    subscription = service.find_by_id(subscription_id)

    if subscription is None:
        raise HTTPException(404, "Абонемент не найден")

    return subscription


# Создание абонемента
@router.post(
    "",
    response_model=SubscriptionDTO,
    status_code=201
)
def create_subscription(
    dto: CreateSubscriptionDTO,
    db: Session = Depends(get_db)
):
    service = SubscriptionServiceImpl(db)

    subscription = Subscription(
        **dto.model_dump(),
        remaining_lessons=dto.total_lessons,
        status=(
            SubscriptionStatus.EXPIRED
            if dto.end_date < date.today()
            else SubscriptionStatus.ACTIVE
        )
    )

    try:
        return service.save(subscription)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Конфликт данных")


# Изменение абонемента
@router.put(
    "/{subscription_id}",
    response_model=SubscriptionDTO
)
def update_subscription(
    subscription_id: int,
    dto: UpdateSubscriptionDTO,
    db: Session = Depends(get_db)
):
    service = SubscriptionServiceImpl(db)

    subscription = service.find_by_id(subscription_id)

    if subscription is None:
        raise HTTPException(404, "Абонемент не найден")

    if dto.student_id != subscription.student_id:
        raise HTTPException(
            400,
            "Нельзя передать абонемент другому ученику"
        )

    # Вычисляем количество уже использованных занятий
    used_lessons = (
        subscription.total_lessons
        - subscription.remaining_lessons
    )

    if dto.total_lessons < used_lessons:
        raise HTTPException(
            400,
            "Общее количество занятий меньше использованных"
        )

    # Обновляем основные поля
    for field, value in dto.model_dump().items():
        setattr(subscription, field, value)

    # Пересчитываем оставшееся количество занятий
    subscription.remaining_lessons = (
        dto.total_lessons - used_lessons
    )

    # Обновляем статус абонемента
    if subscription.status != SubscriptionStatus.CANCELLED:

        if subscription.remaining_lessons == 0:
            subscription.status = SubscriptionStatus.COMPLETED

        elif subscription.end_date < date.today():
            subscription.status = SubscriptionStatus.EXPIRED

        else:
            subscription.status = SubscriptionStatus.ACTIVE

    try:
        return service.save(subscription)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Конфликт данных")


# Списание одного занятия
@router.post(
    "/{subscription_id}/use-lesson",
    response_model=SubscriptionDTO
)
def use_lesson(
    subscription_id: int,
    db: Session = Depends(get_db)
):
    service = SubscriptionServiceImpl(db)

    if service.find_by_id(subscription_id) is None:
        raise HTTPException(404, "Абонемент не найден")

    try:
        return service.use_lesson(subscription_id)

    except ValueError as error:
        raise HTTPException(400, str(error))


# Удаление абонемента
@router.delete(
    "/{subscription_id}",
    status_code=204
)
def delete_subscription(
    subscription_id: int,
    db: Session = Depends(get_db)
):
    service = SubscriptionServiceImpl(db)

    if service.find_by_id(subscription_id) is None:
        raise HTTPException(404, "Абонемент не найден")

    try:
        service.delete_by_id(subscription_id)
        return Response(status_code=204)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Невозможно удалить запись")