from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.api.v1.admin.service import AdminService
from src.core.database import get_async_session
from src.core.repositories import UsersRepository, PersonsRepository


def get_admin_service(session: AsyncSession = Depends(get_async_session)):
    users_repository = UsersRepository(session)
    persons_repository = PersonsRepository(session)
    return AdminService(users_repository, persons_repository)
