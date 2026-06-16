from datetime import datetime, timedelta, timezone
from os import getenv

import jwt


def decode_token(token: str) -> dict:
    return jwt.decode(token, getenv("JWT_SECRET", "mysecret"), algorithms=["HS256"])


def encode_token(data: dict, expiration_minutes: int = 120) -> str:
    return jwt.encode(
        payload={
            **data,
            "iat": datetime.now(tz=timezone.utc),
            "exp": datetime.now(tz=timezone.utc) + timedelta(minutes=expiration_minutes),
        },
        key=getenv("JWT_SECRET", "mysecret"),
        algorithm="HS256",
    )
