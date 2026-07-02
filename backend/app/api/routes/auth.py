from fastapi import APIRouter, status

from app.api.deps import CurrentUser, DbSession
from app.schemas.auth import AuthResponse, LoginRequest
from app.schemas.common import Message
from app.schemas.user import UserCreate, UserOut
from app.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=AuthResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
)
def register(data: UserCreate, db: DbSession) -> AuthResponse:
    return AuthService(db).register(data)


@router.post("/login", response_model=AuthResponse, summary="Log in")
def login(data: LoginRequest, db: DbSession) -> AuthResponse:
    return AuthService(db).login(data.email, data.password)


@router.get("/me", response_model=UserOut, summary="Get the current user")
def me(current_user: CurrentUser) -> UserOut:
    return current_user


@router.post("/logout", response_model=Message, summary="Log out")
def logout(current_user: CurrentUser) -> Message:
    # JWT is stateless; the client simply discards the token.
    return Message(detail="Successfully logged out")
