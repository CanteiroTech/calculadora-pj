from typing import List
from uuid import UUID

from src.api.v1.debts.repository import DebtsRepository
from src.api.v1.debts.schemas import DebtsInput, DebtsSchema, DebtsUpdate


class DebtsService:
    def __init__(self):
        self.repository = DebtsRepository()

    async def get_all(self) -> List[DebtsSchema]:
        return [DebtsSchema.model_validate(e) for e in await self.repository.get_all()]

    async def create_debt(self, token_sub, data: DebtsInput) -> DebtsSchema:
        return DebtsSchema.model_validate(await self.repository.create_debt(data.model_dump(), token_sub))

    async def update_debt(self, data: DebtsUpdate) -> DebtsSchema:
        return DebtsSchema.model_validate(await self.repository.upsert(data.model_dump()))

    async def delete_debt(self, uuid: UUID) -> None:
        return await self.repository.delete(uuid)
