from uuid import UUID

from sqlalchemy import insert
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.common.schemas import LoggedUser
from src.api.v1.incomes.schemas import IncomeInput
from src.core.models import Incomes, PersonsIncomes
from src.core.repositories.repository import Repository


class IncomesRepository(Repository[Incomes]):
    def __init__(self, session: AsyncSession):
        super().__init__(Incomes, session)

    async def create_income(self, data: IncomeInput, user: LoggedUser):
        income = await self.insert(data.model_dump())
        stmt = (
            insert(PersonsIncomes)
            .values({"income_uuid": income.uuid, "person_uuid": user.person_uuid})
            .returning(PersonsIncomes)
        )
        await self.session.execute(stmt)
        await self.session.commit()
        await self.session.refresh(income)
        await self.session.close()
        return income

    async def create_partner_income(self, partner_uuid: str, data: IncomeInput):
        try:
            income = await self.insert(data.model_dump())
            stmt = insert(PersonsIncomes).values({"income_uuid": income.uuid, "person_uuid": UUID(partner_uuid)})
            await self.session.execute(stmt)
            await self.session.commit()
            await self.session.close()
            return income
        except Exception as e:
            await self.session.rollback()
            raise e
