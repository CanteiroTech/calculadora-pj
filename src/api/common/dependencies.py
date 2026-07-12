import json
from typing import Annotated

from fastapi import Depends, status
from fastapi.exceptions import HTTPException
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import ExpiredSignatureError
from sqlalchemy import text

from src.api.common.schemas import LoggedUser
from src.core.database import async_session_factory
from src.core.security import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


async def get_logged_user(
    token: Annotated[str, Depends(oauth2_scheme)],
) -> LoggedUser:
    try:
        db = async_session_factory()
        decoded_token = decode_token(token)
        stmt = text("SELECT uuid, email, person_uuid FROM users WHERE email = :email")
        result = await db.execute(stmt, {"email": decoded_token.sub})
        print(decoded_token.sub)
        await db.close()
        data = result.mappings().one_or_none()
        if not data:
            raise HTTPException(detail="User not found", status_code=status.HTTP_401_UNAUTHORIZED)
        return LoggedUser(**data)
    except ExpiredSignatureError:
        raise HTTPException(detail="Token expired", status_code=status.HTTP_401_UNAUTHORIZED)
