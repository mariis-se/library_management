from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.config.database import get_db
from app.entity import Lesson, LessonStatus

from app.dto import (
    LessonDTO,
    CreateLessonDTO,
    UpdateLessonDTO
)

from app.service.impl.lesson_service_impl import LessonServiceImpl


router = APIRouter(
    prefix="/api/lessons",
    tags=["Lessons"]
)


# Получение всех занятий
@router.get("", response_model=list[LessonDTO])
def get_all_lessons(
    db: Session = Depends(get_db)
):
    service = LessonServiceImpl(db)
    return service.find_all()


# Получение предстоящих занятий
@router.get("/upcoming", response_model=list[LessonDTO])
def get_upcoming_lessons(
    db: Session = Depends(get_db)
):
    service = LessonServiceImpl(db)
    return service.find_upcoming()


# Получение занятий на определённую дату
@router.get("/date", response_model=list[LessonDTO])
def get_lessons_by_date(
    lesson_date: date,
    db: Session = Depends(get_db)
):
    service = LessonServiceImpl(db)
    return service.find_by_date(lesson_date)


# Получение занятий по статусу
@router.get("/status", response_model=list[LessonDTO])
def get_lessons_by_status(
    status: LessonStatus,
    db: Session = Depends(get_db)
):
    service = LessonServiceImpl(db)
    return service.find_by_status(status)


# Получение расписания группы
@router.get("/group/{group_id}", response_model=list[LessonDTO])
def get_lessons_by_group(
    group_id: int,
    db: Session = Depends(get_db)
):
    service = LessonServiceImpl(db)
    return service.find_by_group_id(group_id)


# Получение занятия по ID
@router.get("/{lesson_id}", response_model=LessonDTO)
def get_lesson(
    lesson_id: int,
    db: Session = Depends(get_db)
):
    service = LessonServiceImpl(db)

    lesson = service.find_by_id(lesson_id)

    if lesson is None:
        raise HTTPException(404, "Занятие не найдено")

    return lesson


# Создание занятия
@router.post("", response_model=LessonDTO, status_code=201)
def create_lesson(
    dto: CreateLessonDTO,
    db: Session = Depends(get_db)
):
    service = LessonServiceImpl(db)

    lesson = Lesson(
        **dto.model_dump(),
        status=LessonStatus.SCHEDULED
    )

    try:
        return service.save(lesson)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Конфликт данных")


# Изменение занятия
@router.put("/{lesson_id}", response_model=LessonDTO)
def update_lesson(
    lesson_id: int,
    dto: UpdateLessonDTO,
    db: Session = Depends(get_db)
):
    service = LessonServiceImpl(db)

    lesson = service.find_by_id(lesson_id)

    if lesson is None:
        raise HTTPException(404, "Занятие не найдено")

    for field, value in dto.model_dump().items():
        setattr(lesson, field, value)

    try:
        return service.save(lesson)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Конфликт данных")


# Удаление занятия
@router.delete("/{lesson_id}", status_code=204)
def delete_lesson(
    lesson_id: int,
    db: Session = Depends(get_db)
):
    service = LessonServiceImpl(db)

    if service.find_by_id(lesson_id) is None:
        raise HTTPException(404, "Занятие не найдено")

    try:
        service.delete_by_id(lesson_id)
        return Response(status_code=204)

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Невозможно удалить запись")