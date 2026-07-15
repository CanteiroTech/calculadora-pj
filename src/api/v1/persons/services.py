from uuid import UUID

from fastapi import Depends

from src.api.common.dependencies import get_logged_user
from src.api.common.schemas import LoggedUser
from src.api.v1.persons.repository import PersonsRepository
from src.api.v1.persons.schemas import PersonsResponse, PersonsSchema, PersonUpdate


class PersonsService:
    def __init__(self):
        self.repository = PersonsRepository()

    async def get_all_persons(self):
        return await self.repository.get_all()

    async def create_person(self, data: PersonsSchema):
        return await self.repository.insert(data.model_dump())

    async def create_partner(
        self, data: PersonsSchema, user: LoggedUser = Depends(get_logged_user)
    ) -> PersonsResponse:
        return PersonsResponse.model_validate(await self.repository.create_partner(data, user))

    async def update_person(self, data: PersonUpdate):
        return await self.repository.upsert(data.model_dump())

    async def delete_person(self, uuid: UUID):
        return await self.repository.delete(uuid)
