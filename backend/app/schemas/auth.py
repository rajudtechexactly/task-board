from pydantic import BaseModel, EmailStr, Field

from app.schemas.user import UserOut


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1)


class AuthResponse(BaseModel):
    """What the user gets after register or login."""

    access_token: str
    token_type: str = "bearer"
    user: UserOut
