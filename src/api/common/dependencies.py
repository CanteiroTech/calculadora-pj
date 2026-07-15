from typing import Annotated

from fastapi import Depends, status
from fastapi.exceptions import HTTPException
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import ExpiredSignatureError

from src.api.common.schemas import LoggedUser
from src.api.v1.persons.models import Persons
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

        person_data = await person_repository.get_one_by_dict({"uuid": user_data.person_uuid})
        if not person_data:
            raise HTTPException(detail="Person not found", status_code=status.HTTP_401_UNAUTHORIZED)

        logger_user_data = {
            **user_data.__dict__,
            "partners": [p.partner for p in person_data.partners] if person_data.partners else [],
        }
        return LoggedUser.model_validate(logger_user_data)
    except ExpiredSignatureError:
        raise HTTPException(detail="Token expired", status_code=status.HTTP_401_UNAUTHORIZED)
