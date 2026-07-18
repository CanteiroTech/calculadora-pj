from typing import List
from uuid import UUID

from fastapi import HTTPException

from src.api.common.schemas import LoggedUser
from src.api.v1.debts.schemas import DebtsInput, DebtsSchema, DebtsUpdate
from src.core.repositories import DebtsRepository


class DebtsService:
    def __init__(self):
        self.repository = DebtsRepository()

    async def get_all(self) -> List[DebtsSchema]:
        return [DebtsSchema.model_validate(e) for e in await self.repository.get_all()]

    async def create_debt(self, data: DebtsInput, user: LoggedUser) -> DebtsSchema:
        return DebtsSchema.model_validate(await self.repository.create_debt(data, user))

    async def create_partner_debt(self, partner_uuid: UUID, data: DebtsInput, user: LoggedUser) -> DebtsSchema:
        if user.partners and all(partner_uuid != partner.uuid for partner in user.partners):
            raise HTTPException(status_code=403, detail="Partner not permitted")
        return DebtsSchema.model_validate(await self.repository.create_partner_debt(str(partner_uuid), data))

    async def update_debt(self, data: DebtsUpdate) -> DebtsSchema:
        return DebtsSchema.model_validate(await self.repository.upsert(data.model_dump()))

    async def delete_debt(self, uuid: UUID) -> None:
        return await self.repository.delete(uuid)
