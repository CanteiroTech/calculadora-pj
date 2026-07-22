
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.common.dependencies import get_logged_user
from src.api.common.schemas import LoggedUser
from src.api.v1.persons.schemas import PersonsSchema, PersonUpdate
from src.core.database import get_async_session
from src.core.repositories import PersonsRepository


class PersonsService:
    def __init__(self, session: AsyncSession = Depends(get_async_session)):
        self.repository = PersonsRepository(session=session)

    async def get_all_persons(self):
        return await self.repository.get_all()

    async def create_person(self, data: PersonsSchema):
        return await self.repository.insert(data.model_dump())

    async def create_partner(self, data: PersonsSchema, user: LoggedUser = Depends(get_logged_user)):
        return await self.repository.create_partner(data, user)

    async def update_person(self, data: PersonUpdate):
        return await self.repository.upsert(data.model_dump())

    async def delete_person(self, uuid: str):
        return await self.repository.delete(uuid)
