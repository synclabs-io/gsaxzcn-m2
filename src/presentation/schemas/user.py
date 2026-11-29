import re
from typing import Annotated
from pydantic import BaseModel, EmailStr, AfterValidator, Field

PASSWORD_RE = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[ #!%]).{3,}$")


def check_password(value: str) -> str:
    if PASSWORD_RE.fullmatch(value) is None:
        raise ValueError(
            "Password must be at least 3 chars long and contain uppercase, "
            "lowercase, digit, and one of: ' ', '#', '!', '%'"
        )
    return value


PasswordStr = Annotated[str, AfterValidator(check_password)]


class UserRegisterRequest(BaseModel):
    email: EmailStr
    password: PasswordStr
    name: str | None = None


class UserRegisterResponse(BaseModel):
    success: bool = True


class UserAuthRequest(BaseModel):
    email: str = Field(min_length=1)
    password: str = Field(min_length=1)


class UserAuthResponse(BaseModel):
    token: str