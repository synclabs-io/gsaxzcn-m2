from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
import asyncio

from src.infrastructure.interfaces.argon_service import ArgonServiceProtocol
from src.config.argon_service_config import ArgonServiceSettings

class ArgonService(ArgonServiceProtocol):
    """
        Argon2 password hashing service.
    """
    def __init__(self, settings: ArgonServiceSettings):
        self._settings = settings
        self._ph: PasswordHasher | None = None

    @property
    def ph(self) -> PasswordHasher:
        """
            Argon2 initialize password hasher.
        """
        if self._ph is None:
            self._ph = PasswordHasher(
                time_cost=self._settings.time_cost,
                parallelism=self._settings.parallelism,
                hash_len=self._settings.hash_len,
                salt_len=self._settings.salt_len,
                memory_cost=self._settings.memory_cost,
            )
        return self._ph

    async def hash(self, password: str) -> str:
        """
            asyncio hash password method.
        """
        return await asyncio.to_thread(self.ph.hash, password)

    async def verify(self, hash: str, password: str) -> bool:
        """
            asyncio verify password method.
        """
        try:
            return await asyncio.to_thread(self.ph.verify, hash, password)
        except VerifyMismatchError:
            return False