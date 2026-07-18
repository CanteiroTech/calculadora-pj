from typing import Annotated

from fastapi import Depends, status
from fastapi.exceptions import HTTPException
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import ExpiredSignatureError
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.common.schemas import LoggedUser
from src.core.database import get_async_session
from src.core.models import Persons
from src.core.enums import UserRolesEnum
from src.core.models import Users
from src.core.repositories.repository import Repository
from src.core.security import decode_token
from src.api.common.services import CommonServices
from src.core.repositories.users_repository import UsersRepository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

async def get_common_service(session: AsyncSession = Depends(get_async_session)):
    return CommonServices(UsersRepository(session))


async def get_logged_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    session: AsyncSession = Depends(get_async_session)
) -> LoggedUser:
    try:
        decoded_token = decode_token(token)
        user_repository = Repository(Users, session)
        person_repository = Repository(Persons, session)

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
