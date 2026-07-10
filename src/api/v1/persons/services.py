from uuid import UUID

from src.api.v1.persons.repository import PersonsRepository
from src.api.v1.persons.schemas import PersonsSchema, PersonUpdate


class PersonsService:
    def __init__(self):
        self.repository = PersonsRepository()

    async def get_all_persons(self):
        return await self.repository.get_all()

    async def create_person(self, data: PersonsSchema):
        return await self.repository.insert(data.model_dump())

    async def update_person(self, data: PersonUpdate):
        return await self.repository.upsert(data.model_dump())

    async def delete_person(self, uuid: UUID):
        return await self.repository.delete(uuid)
