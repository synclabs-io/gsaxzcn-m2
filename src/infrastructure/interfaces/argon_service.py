from typing import Protocol

class ArgonServiceProtocol(Protocol):
    """
        Protocol for Argon2 hasher service.
    """
    async def hash(self, password: str) -> str:
        ...

    async def verify(self, hash: str, password: str) -> bool:
        ...