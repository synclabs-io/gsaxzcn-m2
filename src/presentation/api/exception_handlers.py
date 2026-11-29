from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from src.domain.exceptions.errors import (
    ApplicationError,
    InvalidCredentialsError,
    ForbiddenError,
    UserAlreadyExistsError,
)
from src.infrastructure.logger.logger import logger

STATUS_MAP: dict[type[ApplicationError], int] = {
    UserAlreadyExistsError: 422,
    InvalidCredentialsError: 422,
    ForbiddenError: 403,
}

def setup_exceptions_handlers(app: FastAPI) -> None:
    @app.exception_handler(UserAlreadyExistsError)
    @app.exception_handler(InvalidCredentialsError)
    async def unprocessable_handler(request: Request, exc: ApplicationError):
        return JSONResponse(status_code=422, content={"detail": exc.message})

    @app.exception_handler(ForbiddenError)
    async def forbidden_handler(request: Request, exc: ForbiddenError):
        return JSONResponse(status_code=403, content={"detail": exc.message})

    @app.exception_handler(Exception)
    async def internal_error_handler(request: Request, exc: Exception):
        logger.exception(f"Unhandled error: {exc}")
        return JSONResponse(status_code=500, content={"detail": "Internal server error"})