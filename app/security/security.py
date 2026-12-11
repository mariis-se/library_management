import os
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv
from pwdlib import PasswordHash
from jwt.exceptions import InvalidTokenError
from uuid import uuid4


load_dotenv()


SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60")
)

if not SECRET_KEY or len(SECRET_KEY) < 32:
    raise RuntimeError("Не настроен безопасный SECRET_KEY")


password_hash = PasswordHash.recommended()


# Хеширование пароля
def hash_password(password: str) -> str:
    return password_hash.hash(password)


# Проверка пароля
def verify_password(
    password: str,
    hashed_password: str
) -> bool:

    if not hashed_password.startswith("$argon2id$"):
        return False

    return password_hash.verify(
        password,
        hashed_password
    )


# Создание JWT-токена
def create_access_token(data: dict) -> str:

    to_encode = data.copy()

    now = datetime.now(timezone.utc)

    expire = now + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({
        "iat": now,
        "exp": expire,
        "jti": str(uuid4())
    })

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# Проверка и декодирование токена
def decode_access_token(token: str) -> dict | None:

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"require": ["exp", "sub", "jti", "iat"]}
        )

        return payload

    except InvalidTokenError:
        return None