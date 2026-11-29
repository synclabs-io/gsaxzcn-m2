from datetime import datetime, timezone, timedelta
import jwt

from src.infrastructure.interfaces.jwt_service import JWTServiceProtocol
from src.config.jwt_service_config import JWTServiceConfig

class JWTService(JWTServiceProtocol):
    def __init__(self, settings: JWTServiceConfig):
        self._settings = settings

    async def create_access_token(self, user_id: int) -> str:
        payload = {
            "sub": str(user_id),
            "exp": datetime.now(timezone.utc) + timedelta(minutes=self._settings.expire_minutes)
        }

        return jwt.encode(payload=payload, key=self._settings.secret, algorithm=self._settings.algorithm)

    async def decode_access_token(self, token: str) -> int | None:
        try:
            payload = jwt.decode(token, self._settings.secret, algorithms=[self._settings.algorithm])

            sub = payload.get("sub")
            if sub == None:
                return None

            return int(sub)
        except (jwt.PyJWTError, ValueError):
            return None