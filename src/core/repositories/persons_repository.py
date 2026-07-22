from sqlite3 import IntegrityError

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import insert, select

from src.api.common.schemas import LoggedUser
from src.api.v1.persons.schemas import PersonsSchema
from src.core.models import Persons, PersonsPartners
from src.core.repositories.repository import Repository


class PersonsRepository(Repository[Persons]):
    def __init__(self, session: AsyncSession):
        super().__init__(Persons, session)

    async def create_partner(self, data: PersonsSchema, user: LoggedUser) -> Persons:
        try:
            partner = await self.insert(data.model_dump())
            stmt = insert(PersonsPartners).values(
                {
                    "person_uuid": user.person_uuid,
                    "partner_uuid": partner.uuid,
                }
            )
            await self.session.execute(stmt)
            await self.session.commit()
            await self.session.refresh(partner)
            await self.session.close()
            return partner
        except Exception:
            await self.session.rollback()
            raise IntegrityError("Not able to create partner")

    async def get_all_partners(self):
        stmt = select(PersonsPartners)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())
