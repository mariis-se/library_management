from sqlalchemy.orm import Session

from app.entity.revoked_token import RevokedToken


class RevokedTokenRepository:

    def __init__(self, db: Session):
        self.db = db

    # Проверка отозванного токена
    def exists(self, jti: str) -> bool:

        token = self.db.get(
            RevokedToken,
            jti
        )

        return token is not None

    # Сохранение отозванного токена
    def save(self, token: RevokedToken):

        self.db.add(token)
        self.db.flush()

        return token