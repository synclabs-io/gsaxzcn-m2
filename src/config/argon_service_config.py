from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from functools import lru_cache

class ArgonServiceSettings(BaseSettings):
    """
        Pydantic env settings for ArgonService.
    """
    time_cost: int = Field(
        default=3, alias="ARGON_TIME_COST"
    )

    parallelism: int = Field(
        default=4, alias="ARGON_PARALLELISM"
    )

    hash_len: int = Field(
        default=32, alias="ARGON_HASH_LEN"
    )

    salt_len: int = Field(
        default=16, alias="ARGON_SALT_LEN"
    )

    memory_cost: int = Field(
        default=65536, alias="ARGON_MEMORY_COST"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

@lru_cache(maxsize=1)
def get_argon_service_settings() -> ArgonServiceSettings:
    return ArgonServiceSettings()