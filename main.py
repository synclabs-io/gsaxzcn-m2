from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.application.services.user_service import UserService
from src.config.admin_config import get_admin_config
from src.infrastructure.db.repositories.user_repository import UserRepository
from src.presentation.deps import (
    _argon_service,
    _jwt_service,
    get_db_config,
)
from src.presentation.api.exception_handlers import setup_exceptions_handlers
from src.presentation.api.routers.auth import router as auth_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    admin_cfg = get_admin_config()
    db = get_db_config()

    async with db.async_session() as session:
        service = UserService(
            repo=UserRepository(session),
            jwt=_jwt_service,
            hasher=_argon_service,
        )
        await service.ensure_default_admin(
            email=admin_cfg.email,
            password=admin_cfg.password,
            name=admin_cfg.name,
        )
        await session.commit()

    yield


app = FastAPI(
    title="Educational Platform API",
    lifespan=lifespan,
)

setup_exceptions_handlers(app)
app.include_router(auth_router)