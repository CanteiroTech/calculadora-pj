from typing import List
from uuid import UUID

from fastapi import HTTPException

from src.api.common.schemas import LoggedUser
from src.core.repositories import IncomesRepository
from src.api.v1.incomes.schemas import IncomeInput, IncomeSchema, IncomeUpdate


class IncomesService:
    def __init__(self):
        self.repository = IncomesRepository()

    async def get_incomes(self) -> List[IncomeSchema]:
        return [IncomeSchema.model_validate(item) for item in await self.repository.get_all()]

    async def create_income(self, data: IncomeInput, user: LoggedUser) -> IncomeSchema:
        return IncomeSchema.model_validate(await self.repository.create_income(data, user))

    async def create_partner_income(self, partner_uuid: UUID, data: IncomeInput, user: LoggedUser) -> IncomeSchema:
        if user.partners and all(partner_uuid != partner.uuid for partner in user.partners):
            raise HTTPException(status_code=403, detail="Partner not permitted")
        return IncomeSchema.model_validate(await self.repository.create_partner_income(str(partner_uuid), data))

    async def update_income(self, data: IncomeUpdate) -> IncomeSchema:
        return IncomeSchema.model_validate(await self.repository.upsert(data.model_dump()))

    async def delete_income(self, uuid: UUID) -> None:
        return await self.repository.delete(uuid)
