from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class RegisterUserCommand:
    email: str
    password: str
    name: str | None = None


@dataclass(frozen=True, slots=True)
class AuthenticateUserCommand:
    email: str
    password: str