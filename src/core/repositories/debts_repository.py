from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import insert

from src.api.common.schemas import LoggedUser
from src.core.models import Debts
from src.api.v1.debts.schemas import DebtsInput
from src.core.models import PersonsDebts
from src.core.repositories.repository import Repository


class DebtsRepository(Repository[Debts]):
    def __init__(self, session: AsyncSession):
        super().__init__(Debts, session)

    async def create_debt(self, data: DebtsInput, user: LoggedUser):
        try:
            debt = await self.insert(data.model_dump())
            stmt = (
                insert(PersonsDebts)
                .values({"person_uuid": user.person_uuid, "debt_uuid": debt.uuid})
                .returning(PersonsDebts.uuid)
            )
            await self.session.execute(stmt)
            await self.session.commit()
            return debt
        except Exception as e:
            await self.session.rollback()
            raise e

    async def create_partner_debt(self, partner_uuid: str, data: DebtsInput):
        try:
            debt = await self.insert(data.model_dump())
            stmt = insert(PersonsDebts).values({"person_uuid": UUID(partner_uuid), "debt_uuid": debt.uuid})
            await self.session.execute(stmt)
            await self.session.commit()
            await self.session.close()
            return debt
        except Exception as e:
            await self.session.rollback()
            raise e
