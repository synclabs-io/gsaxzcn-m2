
class ApplicationError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)

class UserAlreadyExistsError(ApplicationError):
    def __init__(self, email: str) -> None:
        super().__init__(
            f"User with email '{email}' already exists",
        )

class InvalidCredentialsError(ApplicationError):
    def __init__(self) -> None:
        super().__init__("invalid data")

class ForbiddenError(ApplicationError):
    def __init__(self, message: str = "Forbidden for you") -> None:
        super().__init__(message)