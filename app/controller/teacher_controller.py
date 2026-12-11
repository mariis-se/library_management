from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.config.database import get_db
from app.entity import Teacher

from app.dto import (
    TeacherDTO,
    CreateTeacherDTO,
    UpdateTeacherDTO
)

from app.service.impl.teacher_service_impl import TeacherServiceImpl

router = APIRouter(
    prefix="/api/teachers",
    tags=["Teachers"]
)

# Получение всех преподавателей
@router.get("", response_model=list[TeacherDTO])
def get_all_teachers(db: Session = Depends(get_db)):
    service = TeacherServiceImpl(db)
    return service.find_all()

# Поиск по имени или фамилии
@router.get("/search", response_model=list[TeacherDTO])
def search_teachers(
    name: str,
    db: Session = Depends(get_db)
):
    service = TeacherServiceImpl(db)
    return service.find_by_name(name)

# Поиск по опыту работы
@router.get("/experience", response_model=list[TeacherDTO])
def get_teachers_by_experience(
    min_years: int,
    db: Session = Depends(get_db)
):
    service = TeacherServiceImpl(db)
    return service.find_by_experience(min_years)

# Получение преподавателя по ID
@router.get("/{teacher_id}", response_model=TeacherDTO)
def get_teacher(
    teacher_id: int,
    db: Session = Depends(get_db)
):
    service = TeacherServiceImpl(db)
    teacher = service.find_by_id(teacher_id)

    if teacher is None:
        raise HTTPException(404, "Преподаватель не найден")

    return teacher

# Создание преподавателя
@router.post("", response_model=TeacherDTO, status_code=201)
def create_teacher(
    dto: CreateTeacherDTO,
    db: Session = Depends(get_db)
):
    service = TeacherServiceImpl(db)

    teacher = Teacher(**dto.model_dump())

    try:
        return service.save(teacher)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Конфликт данных")

# Изменение преподавателя
@router.put("/{teacher_id}", response_model=TeacherDTO)
def update_teacher(
    teacher_id: int,
    dto: UpdateTeacherDTO,
    db: Session = Depends(get_db)
):
    service = TeacherServiceImpl(db)
    teacher = service.find_by_id(teacher_id)

    if teacher is None:
        raise HTTPException(404, "Преподаватель не найден")

    for field, value in dto.model_dump().items():
        setattr(teacher, field, value)

    try:
        return service.save(teacher)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Конфликт данных")

# Удаление преподавателя
@router.delete("/{teacher_id}", status_code=204)
def delete_teacher(
    teacher_id: int,
    db: Session = Depends(get_db)
):
    service = TeacherServiceImpl(db)

    if service.find_by_id(teacher_id) is None:
        raise HTTPException(404, "Преподаватель не найден")

    try:
        service.delete_by_id(teacher_id)
        return Response(status_code=204)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Невозможно удалить запись")