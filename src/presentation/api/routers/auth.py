from fastapi import APIRouter

from src.application.command.user_service_commands import (
    AuthenticateUserCommand,
    RegisterUserCommand,
)
from src.presentation.deps import UserServiceDep
from src.presentation.schemas.user import (
    UserRegisterRequest, UserRegisterResponse
)

router = APIRouter(prefix="/school-api", tags=["Auth"])

@router.post("/register", status_code=201, response_model=UserRegisterResponse)
async def register_handler(
    body: UserRegisterRequest,
    service: UserServiceDep,
) -> UserRegisterResponse:
    cmd = RegisterUserCommand(
        email=body.email,
        password=body.password,
        name=body.name,
    )
    await service.register_student(cmd)
    return UserRegisterResponse(success=True)