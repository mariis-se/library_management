from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.config.database import get_db
from app.entity import Group

from app.dto import (
    GroupDTO,
    CreateGroupDTO,
    UpdateGroupDTO
)

from app.service.impl.group_service_impl import GroupServiceImpl

router = APIRouter(
    prefix="/api/groups",
    tags=["Groups"]
)

# Получение всех групп
@router.get("", response_model=list[GroupDTO])
def get_all_groups(db: Session = Depends(get_db)):
    service = GroupServiceImpl(db)
    return service.find_all()

# Получение групп со свободными местами
@router.get("/available", response_model=list[GroupDTO])
def get_available_groups(db: Session = Depends(get_db)):
    service = GroupServiceImpl(db)
    return service.find_available()

# Поиск групп по уровню английского
@router.get("/level", response_model=list[GroupDTO])
def get_groups_by_level(
    level: str,
    db: Session = Depends(get_db)
):
    service = GroupServiceImpl(db)
    return service.find_by_english_level(level)

# Получение групп преподавателя
@router.get("/teacher/{teacher_id}", response_model=list[GroupDTO])
def get_groups_by_teacher(
    teacher_id: int,
    db: Session = Depends(get_db)
):
    service = GroupServiceImpl(db)
    return service.find_by_teacher_id(teacher_id)

# Получение группы по ID
@router.get("/{group_id}", response_model=GroupDTO)
def get_group(
    group_id: int,
    db: Session = Depends(get_db)
):
    service = GroupServiceImpl(db)
    group = service.find_by_id(group_id)

    if group is None:
        raise HTTPException(404, "Группа не найдена")

    return group

# Создание группы
@router.post("", response_model=GroupDTO, status_code=201)
def create_group(
    dto: CreateGroupDTO,
    db: Session = Depends(get_db)
):
    service = GroupServiceImpl(db)

    group = Group(**dto.model_dump())

    try:
        return service.save(group)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Конфликт данных")

# Изменение группы
@router.put("/{group_id}", response_model=GroupDTO)
def update_group(
    group_id: int,
    dto: UpdateGroupDTO,
    db: Session = Depends(get_db)
):
    service = GroupServiceImpl(db)
    group = service.find_by_id(group_id)

    if group is None:
        raise HTTPException(404, "Группа не найдена")

    for field, value in dto.model_dump().items():
        setattr(group, field, value)

    try:
        return service.save(group)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Конфликт данных")

# Удаление группы
@router.delete("/{group_id}", status_code=204)
def delete_group(
    group_id: int,
    db: Session = Depends(get_db)
):
    service = GroupServiceImpl(db)

    if service.find_by_id(group_id) is None:
        raise HTTPException(404, "Группа не найдена")

    try:
        service.delete_by_id(group_id)
        return Response(status_code=204)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Невозможно удалить запись")