from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.api.v1.users.service import UsersService
from src.core.database import get_async_session
from src.core.repositories import UsersRepository


def get_users_service(session: AsyncSession = Depends(get_async_session)):
    users_repository = UsersRepository(session)
    return UsersService(users_repository)
