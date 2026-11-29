from sqlalchemy.ext.asyncio import (
    AsyncSession,
    AsyncEngine,
    async_sessionmaker,
    create_async_engine,
)
from typing import Optional, Final

from src.config.database_config import DatabaseSettings

class DatabaseConfig:
    _DEFAULT_POOL_SIZE: Final[int] = 20 
    _DEFAULT_MAX_OVERFLOW: Final[int] = 10 
    _POOL_RECYCLE: Final[int] = 3600

    def __init__(self, settings: DatabaseSettings, echo: bool = False):
        self._settings = settings
        self._echo = echo
        self._async_engine: Optional[AsyncEngine] = None
        self._async_session: Optional[async_sessionmaker[AsyncSession]] = None

    @property
    def async_engine(self) -> AsyncEngine:
        if self._async_engine is None:
                self._async_engine = create_async_engine(
                    url=self._settings.get_db_url,
                    echo=self._echo,
                    pool_size=self._DEFAULT_POOL_SIZE,
                    max_overflow=self._DEFAULT_MAX_OVERFLOW,
                    pool_recycle=self._POOL_RECYCLE,
                    pool_pre_ping=True,
                )
        return self._async_engine

    @property
    def async_session(self) -> async_sessionmaker[AsyncSession]:
        if self._async_session is None:
                self._async_session = async_sessionmaker(
                    bind=self.async_engine,
                    class_=AsyncSession,
                    expire_on_commit=False,
                    autocommit=False,
                    autoflush=False,
                )
        return self._async_session

    async def connect(self) -> None:
            _ = self.async_engine

    async def disconnect(self) -> None:
        if self._async_engine is not None:
                await self._async_engine.dispose()
                self._async_engine = None
                self._async_session = None