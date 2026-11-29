from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseSettings):
    user: str = Field(alias="MYSQL_USER")
    password: str = Field(alias="MYSQL_PASSWORD")
    db: str = Field(alias="MYSQL_DB")
    host: str = Field(alias="DB_HOST")
    port: int = Field(alias="DB_PORT")

    @property
    def get_db_url(self) -> str:
        return (
            f"mysql+aiomysql://"
            f"{self.user}:{self.password}@"
            f"{self.host}:{self.port}/{self.db}"
        )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache(maxsize=1)
def get_database_settings() -> DatabaseSettings:
    return DatabaseSettings()