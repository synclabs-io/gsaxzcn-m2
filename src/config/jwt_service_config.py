from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from functools import lru_cache

class JWTServiceConfig(BaseSettings):
    """
        Pydantic env settings for JWTService.
    """
    secret: str = Field(
        alias="JWT_SECRET_KEY"
    )

    algorithm: str = Field(
        default="HS256", alias="JWT_ALGORITHM"
    )

    expire_minutes: int = Field(
        default=60 * 24, alias="JWT_EXPIRE_MINUTES"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

@lru_cache(maxsize=1)
def get_jwt_service_config() -> JWTServiceConfig:
    return JWTServiceConfig()