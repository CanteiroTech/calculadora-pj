from typing import List
from uuid import UUID

from src.api.common.schemas import LoggedUser
from src.api.v1.incomes.repository import IncomesRepository
from src.api.v1.incomes.schemas import IncomeInput, IncomeSchema, IncomeUpdate


class IncomesService:
    def __init__(self):
        self.repository = IncomesRepository()

    async def get_incomes(self) -> List[IncomeSchema]:
        return [IncomeSchema.model_validate(item) for item in await self.repository.get_all()]

    async def create_income(self, data: IncomeInput, user: LoggedUser) -> IncomeSchema:
        return IncomeSchema.model_validate(await self.repository.create_income(data, user))

    async def update_income(self, data: IncomeUpdate) -> IncomeSchema:
        return IncomeSchema.model_validate(await self.repository.upsert(data.model_dump()))

    async def delete_income(self, uuid: UUID) -> None:
        return await self.repository.delete(uuid)
