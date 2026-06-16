from typing import Annotated

from fastapi import Depends, status
from fastapi.exceptions import HTTPException
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import ExpiredSignatureError

from src.core.security import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    try:
        return decode_token(token)
    except ExpiredSignatureError:
        raise HTTPException(detail="Token expired", status_code=status.HTTP_401_UNAUTHORIZED)
