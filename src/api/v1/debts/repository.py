from sqlalchemy.sql import insert

from src.api.common.schemas import LoggedUser
from src.api.v1.debts.models import Debts
from src.api.v1.debts.schemas import DebtsInput
from src.api.v1.persons.models import PersonsDebts
from src.core.repository import Repository


class DebtsRepository(Repository[Debts]):
    def __init__(self):
        super().__init__(Debts)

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
