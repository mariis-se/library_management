from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.config.database import get_db
from app.entity import Student

from app.dto import (
    StudentDTO,
    CreateStudentDTO,
    UpdateStudentDTO
)

from app.service.impl import StudentServiceImpl


router = APIRouter(
    prefix="/api/students",
    tags=["Students"]
)


# Получение всех учеников
@router.get("", response_model=list[StudentDTO])
def get_all_students(db: Session = Depends(get_db)):

    service = StudentServiceImpl(db)

    return service.find_all()


# Поиск учеников по имени или фамилии
@router.get("/search", response_model=list[StudentDTO])
def search_students(
    name: str,
    db: Session = Depends(get_db)
):

    service = StudentServiceImpl(db)

    return service.find_by_name(name)


# Поиск ученика по email
@router.get("/email", response_model=StudentDTO)
def get_student_by_email(
    email: str,
    db: Session = Depends(get_db)
):

    service = StudentServiceImpl(db)

    student = service.find_by_email(email)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Ученик не найден"
        )

    return student


# Получение учеников определённой группы
@router.get("/group/{group_id}", response_model=list[StudentDTO])
def get_students_by_group(
    group_id: int,
    db: Session = Depends(get_db)
):

    service = StudentServiceImpl(db)

    return service.find_by_group_id(group_id)


# Получение ученика по ID
@router.get("/{student_id}", response_model=StudentDTO)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    service = StudentServiceImpl(db)

    student = service.find_by_id(student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Ученик не найден"
        )

    return student


# Создание нового ученика
@router.post(
    "",
    response_model=StudentDTO,
    status_code=201
)
def create_student(
    dto: CreateStudentDTO,
    db: Session = Depends(get_db)
):

    service = StudentServiceImpl(db)

    student = Student(
        **dto.model_dump(),
        password="DISABLED_TEST_ACCOUNT"
    )

    try:
        return service.save(student)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Нарушение ограничений базы данных"
        )


# Изменение данных ученика
@router.put("/{student_id}", response_model=StudentDTO)
def update_student(
    student_id: int,
    dto: UpdateStudentDTO,
    db: Session = Depends(get_db)
):

    service = StudentServiceImpl(db)

    student = service.find_by_id(student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Ученик не найден"
        )

    for field, value in dto.model_dump().items():
        setattr(student, field, value)

    try:
        return service.save(student)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Нарушение ограничений базы данных"
        )


# Удаление ученика
@router.delete("/{student_id}", status_code=204)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    service = StudentServiceImpl(db)

    student = service.find_by_id(student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Ученик не найден"
        )

    try:
        service.delete_by_id(student_id)

        return Response(status_code=204)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Невозможно удалить связанную запись"
        )