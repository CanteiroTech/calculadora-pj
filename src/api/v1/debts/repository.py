from sqlalchemy import select, text

from src.api.v1.debts.models import Debts
from src.api.v1.users.models import User
from src.core.repository import Repository


class DebtsRepository(Repository[Debts]):
    def __init__(self):
        super().__init__(Debts)

    async def create_debt(self, data: dict, token_sub: str):
        try:
            debt = self.model(**data)
            self.session.add(debt)
            await self.session.refresh(debt)
            users = await self.__get_person_by_email(token_sub)
            insert_query = text("INSERT INTO persons_debts (person_uuid, debt_uuid) VALUES (:person_uuid, :debt_uuid)")
            await self.session.execute(insert_query, {"person_uuid": users.person_uuid, "debt_uuid": debt.uuid})
            await self.session.commit()
            return debt
        except Exception as e:
            await self.session.rollback()
            raise e

    async def __get_person_by_email(self, email: str) -> User:
        stmt = select(User).where(User.email == email)
        result = await self.session.execute(stmt)
        user = result.scalar_one_or_none()
        if not user:
            raise ValueError("User not found")
        return user
