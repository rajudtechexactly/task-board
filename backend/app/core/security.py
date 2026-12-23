"""Passwords and login tokens."""
from datetime import datetime, timedelta, timezone

import bcrypt
from jose import JWTError, jwt

from app.core.config import settings


def password_to_bytes(password: str) -> bytes:
    # bcrypt works with bytes, not text, and it can use only the first 72 bytes.
    return password.encode("utf-8")[:72]


def hash_password(password: str) -> str:
    """Scramble a password. This can not be turned back into the password."""
    hashed = bcrypt.hashpw(password_to_bytes(password), bcrypt.gensalt())
    return hashed.decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    """Check whether the typed password matches the saved hash."""
    return bcrypt.checkpw(password_to_bytes(password), password_hash.encode("utf-8"))


def create_access_token(user_id: int) -> str:
    """Create the token that the user gets after login."""
    expires_at = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    # "sub" (subject) = who the token belongs to. "exp" = when it expires.
    data = {"sub": str(user_id), "exp": expires_at}
    return jwt.encode(data, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_access_token(token: str) -> int | None:
    """Return the user id stored in the token, or None if the token is bad."""
    try:
        # decode() also checks the signature and the expiry time.
        data = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
    except JWTError:
        return None
    return int(data["sub"])
