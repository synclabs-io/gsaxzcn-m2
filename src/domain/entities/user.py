from dataclasses import dataclass
from datetime import datetime
from typing import Self

@dataclass(frozen=True, slots=True)
class User:
    id: int
    email: str
    name: str
    is_admin: bool
    created_at: datetime

    @classmethod
    def create(
        cls,
        id: int,
        email: str,
        name: str,
        is_admin: bool,
        created_at: datetime,
    ) -> Self:
        return cls(
            id=id, email=email, name=name, is_admin=is_admin, created_at=created_at,
        )