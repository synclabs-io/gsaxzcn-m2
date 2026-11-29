from dataclasses import dataclass

from src.domain.entities.user import User

@dataclass(frozen=True, slots=True)
class RegisterUserResult:
    token: str
    user: User