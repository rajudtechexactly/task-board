"""Our own errors, one class for each kind of problem.

When a service writes `raise NotFoundException("Task not found")`, the code
stops there and FastAPI sends this to the user:

    status 404   {"detail": "Task not found"}
"""
from fastapi import HTTPException


class BadRequestException(HTTPException):
    """400: the request does not make sense."""

    def __init__(self, detail: str):
        super().__init__(status_code=400, detail=detail)


class UnauthorizedException(HTTPException):
    """401: we do not know who you are (not logged in)."""

    def __init__(self, detail: str):
        super().__init__(status_code=401, detail=detail)


class ForbiddenException(HTTPException):
    """403: we know who you are, but you are not allowed to do this."""

    def __init__(self, detail: str):
        super().__init__(status_code=403, detail=detail)


class NotFoundException(HTTPException):
    """404: the thing you asked for does not exist."""

    def __init__(self, detail: str):
        super().__init__(status_code=404, detail=detail)


class ConflictException(HTTPException):
    """409: it already exists (for example, the email is already used)."""

    def __init__(self, detail: str):
        super().__init__(status_code=409, detail=detail)
