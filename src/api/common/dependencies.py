from typing import Annotated

from fastapi import Depends, status
from fastapi.exceptions import HTTPException
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import ExpiredSignatureError

from src.api.common.schemas import LoggedUser
from src.api.v1.persons.models import Persons
from src.api.v1.users.enums import UserRolesEnum
from src.api.v1.users.models import User
from src.core.repository import Repository
from src.core.security import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


async def get_logged_user(
    token: Annotated[str, Depends(oauth2_scheme)],
) -> LoggedUser:
    try:
        decoded_token = decode_token(token)
        user_repository = Repository(User)
        person_repository = Repository(Persons)

        user_data = await user_repository.get_one_by_dict({"email": decoded_token.sub})
        if not user_data:
            raise HTTPException(detail="User not found", status_code=status.HTTP_401_UNAUTHORIZED)

        partners = []
        if user_data.role == UserRolesEnum.USER:
            person_data = await person_repository.get_one_by_dict({"uuid": user_data.person_uuid})
            if not person_data:
                raise HTTPException(detail="Person not found", status_code=status.HTTP_401_UNAUTHORIZED)
            partners = [p.partner for p in person_data.partners]

        return LoggedUser.model_validate(
            {
                **user_data.__dict__,
                "partners": partners,
            }
        )
    except ExpiredSignatureError:
        raise HTTPException(detail="Token expired", status_code=status.HTTP_401_UNAUTHORIZED)


async def require_admin(user: LoggedUser = Depends(get_logged_user)):
    if user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
    return user


async def require_basic_user(user: LoggedUser = Depends(get_logged_user)):
    if user.role != "user":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
    return user
