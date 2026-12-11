from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.entity import Student

from app.dto import (
    StudentDTO,
    GroupDTO,
    SubscriptionDTO,
    LessonDTO
)

from app.repository import (
    GroupRepository,
    SubscriptionRepository,
    LessonRepository
)

from app.security.dependencies import get_current_user


router = APIRouter(
    prefix="/api/profile",
    tags=["Profile"]
)


# Получение собственного профиля
@router.get("", response_model=StudentDTO)
def get_profile(
    user: Student = Depends(get_current_user)
):

    return user


# Получение своей учебной группы
@router.get("/group", response_model=GroupDTO | None)
def get_my_group(
    user: Student = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if user.group_id is None:
        return None

    repository = GroupRepository(db)

    return repository.find_by_id(user.group_id)


# Получение своих абонементов
@router.get(
    "/subscriptions",
    response_model=list[SubscriptionDTO]
)
def get_my_subscriptions(
    user: Student = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    repository = SubscriptionRepository(db)

    return repository.find_by_student_id(user.id)


# Получение своего расписания
@router.get(
    "/lessons",
    response_model=list[LessonDTO]
)
def get_my_lessons(
    user: Student = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if user.group_id is None:
        return []

    repository = LessonRepository(db)

    return repository.find_by_group_id(user.group_id)