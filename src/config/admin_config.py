from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, EmailStr
from functools import lru_cache

class AdminConfig(BaseSettings):
    email: EmailStr
    password: str = Field(min_length=3)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

@lru_cache
def get_admin_config() -> AdminConfig:
    return AdminConfig()