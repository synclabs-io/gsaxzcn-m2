from fastapi import APIRouter

from src.application.command.user_service_commands import (
    RegisterUserCommand,
    AuthenticateUserCommand,
)
from src.presentation.deps import UserServiceDep
from src.presentation.schemas.user import (
    UserRegisterRequest,
    UserRegisterResponse,
    UserAuthRequest,
    UserAuthResponse,
)

router = APIRouter(prefix="/school-api", tags=["Auth"])


@router.post("/registr", status_code=201, response_model=UserRegisterResponse)
async def register_handler(
    body: UserRegisterRequest,
    service: UserServiceDep,
) -> UserRegisterResponse:
    cmd = RegisterUserCommand(
        email=body.email,
        password=body.password,
        name=body.name,
    )
    await service.register(cmd)
    return UserRegisterResponse(success=True)


@router.post("/auth", status_code=200, response_model=UserAuthResponse)
async def auth_handler(
    body: UserAuthRequest,
    service: UserServiceDep,
) -> UserAuthResponse:
    cmd = AuthenticateUserCommand(
        email=body.email,
        password=body.password,
    )
    token = await service.authenticate(cmd)
    return UserAuthResponse(token=token)