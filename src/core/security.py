from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from src.api.common.schemas import DecodedToken
from src.core.config import settings


def decode_token(token: str) -> DecodedToken:
    return DecodedToken(**jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm]))


def encode_token(data: dict, expiration_minutes: int = 120) -> str:
    return jwt.encode(
        payload={
            **data,
            "iat": datetime.now(tz=timezone.utc),
            "exp": datetime.now(tz=timezone.utc) + timedelta(minutes=expiration_minutes),
        },
        key=settings.jwt_secret,
        algorithm=settings.jwt_algorithm,
    )


def generate_password_hash(password: str) -> str:
    pwd_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(pwd_bytes, salt)
    return hashed_password.decode("utf-8")


def check_password_hash(plain_password: str, hashed_password: str) -> bool:
    pwd_bytes = plain_password.encode("utf-8")
    hashed_bytes = hashed_password.encode("utf-8")
    return bcrypt.checkpw(pwd_bytes, hashed_bytes)
