from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.infrastructure.interfaces.user_repository import UserRepositoryProtocol
from src.infrastructure.db.models.user_model import UserModel
from src.domain.entities.user import User

class UserRepository(UserRepositoryProtocol):
    def __init__(self, async_factory: AsyncSession) -> None:
        self._async_factory = async_factory

    async def create(self, email, hashed_password, is_admin = False, name = None):
        user = UserModel(
            email=email,
            password=hashed_password,
            name=name,
            is_admin=is_admin,
        )
        self._async_factory.add(user)
        await self._async_factory.commit()
        await self._async_factory.refresh(user)
        return user

    async def get_by_id(self, user_id: int) -> UserModel | None:
        stmt = select(UserModel).where(UserModel.id == user_id)
        result = await self._async_factory.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> UserModel | None:
        stmt = select(UserModel).where(UserModel.email == email)
        result = await self._async_factory.execute(stmt)
        return result.scalar_one_or_none()

    @staticmethod
    def _to_domain(model: UserModel) -> User:
        return User.create(
            id=model.id,
            email=model.email,
            name=model.name,
            is_admin=model.is_admin,
            created_at=model.created_at,
        )