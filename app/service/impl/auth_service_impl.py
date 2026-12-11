from sqlalchemy.orm import Session

from app.entity import Student
from app.dto.auth_dto import RegisterDTO
from app.repository import StudentRepository

from datetime import datetime, timezone

from app.entity.revoked_token import RevokedToken

from app.repository.revoked_token_repository import (
    RevokedTokenRepository
)

from app.security.security import decode_access_token

from app.security.security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthServiceImpl:

    def __init__(self, db: Session):
        self.db = db
        self.repository = StudentRepository(db)

    # Регистрация пользователя
    def register(self, dto: RegisterDTO):

        try:

            existing = self.repository.find_by_email(
                dto.email
            )

            if existing is not None:
                raise ValueError(
                    "Пользователь с такой почтой уже существует"
                )

            student = Student(
                first_name=dto.first_name,
                last_name=dto.last_name,
                email=dto.email,
                password=hash_password(dto.password),
                english_level="A1",
                role="STUDENT",
                group_id=None
            )

            result = self.repository.save(student)

            self.db.commit()
            self.db.refresh(result)

            return result

        except Exception:
            self.db.rollback()
            raise

    # Аутентификация пользователя
    def authenticate(self, email: str, password: str):

        user = self.repository.find_by_email(email)

        if user is None:
            return None

        if not verify_password(password, user.password):
            return None

        return user

    # Вход в систему
    def login(self, email: str, password: str):

        user = self.authenticate(email, password)

        if user is None:
            raise ValueError("Неверный email или пароль")

        token = create_access_token({
            "sub": str(user.id)
        })

        return {
            "access_token": token,
            "token_type": "bearer"
        }

        # Выход из системы
    def logout(self, token: str):

        payload = decode_access_token(token)

        if payload is None:
            raise ValueError("Недействительный токен")

        repository = RevokedTokenRepository(self.db)

        jti = payload["jti"]

        if repository.exists(jti):
            return

        revoked_token = RevokedToken(
            jti=jti,
            expires_at=datetime.fromtimestamp(
                payload["exp"],
                tz=timezone.utc
            )
        )

        try:

            repository.save(revoked_token)

            self.db.commit()

        except Exception:

            self.db.rollback()

            raise