from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.entity import Student
from app.repository.student_repository import StudentRepository
from app.repository.revoked_token_repository import (
    RevokedTokenRepository
)

from app.security.security import decode_access_token


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/auth/login"
)


# Получение текущего пользователя
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> Student:

    credentials_exception = HTTPException(
        status_code=401,
        detail="Не удалось подтвердить личность пользователя",
        headers={"WWW-Authenticate": "Bearer"}
    )

    # Проверка JWT
    payload = decode_access_token(token)

    if payload is None:
        raise credentials_exception

    # Проверка идентификаторов
    try:
        user_id = int(payload["sub"])
        jti = payload["jti"]

    except (ValueError, KeyError, TypeError):
        raise credentials_exception

    # Проверка отозванных токенов
    revoked_repository = RevokedTokenRepository(db)

    if revoked_repository.exists(jti):

        raise HTTPException(
            status_code=401,
            detail="Токен был отозван",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # Поиск пользователя
    repository = StudentRepository(db)

    user = repository.find_by_id(user_id)

    if user is None:
        raise credentials_exception

    if user.role not in ("ADMIN", "STUDENT"):
        raise credentials_exception

    if not user.password.startswith("$argon2id$"):
        raise credentials_exception

    return user


# Проверка прав администратора
def require_admin(
    user: Student = Depends(get_current_user)
) -> Student:

    if user.role != "ADMIN":

        raise HTTPException(
            status_code=403,
            detail="Недостаточно прав доступа"
        )

    return user