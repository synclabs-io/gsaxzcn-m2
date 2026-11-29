from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.services.user_service import UserService
from src.infrastructure.db.repositories.user_repository import UserRepository
from src.infrastructure.security.argon_service import ArgonService
from src.infrastructure.security.jwt_service import JWTService
from src.infrastructure.db.config import DatabaseConfig
from src.config.database_config import get_database_settings
from src.config.argon_service_config import get_argon_service_settings
from src.config.jwt_service_config import get_jwt_service_config

_argon_service = ArgonService(
    settings=get_argon_service_settings()
)
_jwt_service = JWTService(
    settings=get_jwt_service_config()
)

def get_db_config() -> DatabaseConfig:
    return DatabaseConfig(
        settings=get_database_settings(),
    )

DbConfigDep = Annotated[DatabaseConfig, Depends(get_db_config)]

async def get_session(db: DbConfigDep) -> AsyncGenerator[AsyncSession, None]:
    async with db.async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise

SessionDep = Annotated[AsyncSession, Depends(get_session)]

def get_user_repo(session: SessionDep) -> UserRepository:
    return UserRepository(session)

UserRepoDep = Annotated[UserRepository, Depends(get_user_repo)]

def get_user_service(repo: UserRepoDep) -> UserService:
    return UserService(
        repo=repo,
        jwt=_jwt_service,
        hasher=_argon_service,
    )

UserServiceDep = Annotated[UserService, Depends(get_user_service)]