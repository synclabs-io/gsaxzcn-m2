from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from functools import lru_cache

class AdminConfig(BaseSettings):
    email: str = Field(
        alias="ADMIN_EMAIL"
    )

    password: str = Field(
        min_length=3, alias="ADMIN_PASSWORD"
    )

    name: str = Field(
        default="Admin", alias="ADMIN_NAME"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

@lru_cache
def get_admin_config() -> AdminConfig:
    return AdminConfig()