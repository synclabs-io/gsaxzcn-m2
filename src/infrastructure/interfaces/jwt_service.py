from typing import Protocol

class JWTServiceProtocol(Protocol):
    """
        Protocol for jwt service.
    """

    async def create_access_token(self, user_id: int) -> str:
        ...

    async def decode_access_token(self, token: str) -> int | None:
        ...