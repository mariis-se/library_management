from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.config.database import get_db
from app.entity import Student
from app.security.dependencies import oauth2_scheme

from app.dto.auth_dto import (
    RegisterDTO,
    TokenDTO,
    UserDTO
)

from app.service.impl.auth_service_impl import AuthServiceImpl

from app.security.dependencies import (
    get_current_user,
    require_admin
)


router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


# Регистрация пользователя
@router.post(
    "/register",
    response_model=UserDTO,
    status_code=201
)
def register(
    dto: RegisterDTO,
    db: Session = Depends(get_db)
):

    service = AuthServiceImpl(db)

    try:
        return service.register(dto)

    except ValueError as error:
        raise HTTPException(400, str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            409,
            "Пользователь уже существует"
        )


# Вход в систему
@router.post(
    "/login",
    response_model=TokenDTO
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    service = AuthServiceImpl(db)

    try:

        return service.login(
            form_data.username,
            form_data.password
        )

    except ValueError as error:

        raise HTTPException(
            status_code=401,
            detail=str(error),
            headers={"WWW-Authenticate": "Bearer"}
        )


# Получение информации о текущем пользователе
@router.get(
    "/me",
    response_model=UserDTO
)
def get_me(
    user: Student = Depends(get_current_user)
):

    return user


# Проверка прав администратора
@router.get("/admin-check")
def admin_check(
    user: Student = Depends(require_admin)
):

    return {
        "message": "Доступ администратора разрешён",
        "role": user.role
    }

# Выход из системы
@router.post("/logout")
def logout(
    token: str = Depends(oauth2_scheme),
    user: Student = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    service = AuthServiceImpl(db)

    try:

        service.logout(token)

        return {
            "message": "Вы успешно вышли из системы"
        }

    except ValueError as error:

        raise HTTPException(
            status_code=401,
            detail=str(error)
        )