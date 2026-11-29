from src.infrastructure.interfaces.jwt_service import JWTServiceProtocol
from src.infrastructure.interfaces.argon_service import ArgonServiceProtocol
from src.infrastructure.interfaces.user_repository import UserRepositoryProtocol

from src.application.command.user_service_commands import (
    RegisterUserCommand,
    AuthenticateUserCommand,
)
from src.application.common.user_service_common import RegisterUserResult

from src.domain.exceptions.errors import (
    UserAlreadyExistsError,
    InvalidCredentialsError,
)


class UserService:
    def __init__(
        self,
        repo: UserRepositoryProtocol,
        jwt: JWTServiceProtocol,
        hasher: ArgonServiceProtocol,
    ):
        self._repo = repo
        self._jwt = jwt
        self._hasher = hasher

    async def register(self, cmd: RegisterUserCommand) -> RegisterUserResult:
        existing_user = await self._repo.get_by_email(cmd.email)
        if existing_user is not None:
            raise UserAlreadyExistsError(cmd.email)

        hashed_password = await self._hasher.hash(cmd.password)

        user = await self._repo.create(
            email=cmd.email,
            hashed_password=hashed_password,
            is_admin=False,
            name=cmd.name,
        )

        token = await self._jwt.create_access_token(user.id)

        return RegisterUserResult(
            token=token,
            user=self._repo._to_domain(user),
        )

    async def authenticate(self, cmd: AuthenticateUserCommand) -> str:
        user = await self._repo.get_by_email(cmd.email)
        if user is None:
            raise InvalidCredentialsError()

        is_valid = await self._hasher.verify(user.password, cmd.password)
        if not is_valid:
            raise InvalidCredentialsError()

        return await self._jwt.create_access_token(user.id)

    async def ensure_default_admin(self, email: str, password: str, name: str = "Admin") -> None:
        existing = await self._repo.get_by_email(email=email)
        if existing is not None:
            return

        await self._repo.create(
            email=email,
            hashed_password=await self._hasher.hash(password=password),
            name=name,
            is_admin=True,
        )