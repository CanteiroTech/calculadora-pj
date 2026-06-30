from datetime import datetime, timedelta, timezone
from src.core.config import settings

import jwt



def decode_token(token: str) -> dict:
    return jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])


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
