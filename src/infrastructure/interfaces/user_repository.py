from typing import Protocol

from src.infrastructure.db.models.user_model import UserModel
from src.domain.entities.user import User

class UserRepositoryProtocol(Protocol):
    """
        Protocol for UserRepository.
    """
    async def get_by_id(self, user_id: int) -> UserModel | None:
        ...

    async def get_by_email(self, email: str) -> UserModel | None:
        ...

    async def get_by_token(self, token: str) -> UserModel | None:
        ...

    async def create(self, email: str, hashed_password: str, is_admin: bool = False, name: str | None = None) -> UserModel:
        ...

    async def update_token(self, user: UserModel, token: str | None) -> UserModel:
        ...

    @staticmethod
    def _to_domain(model: UserModel) -> User:
        ...