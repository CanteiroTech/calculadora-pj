from sqlalchemy import insert
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.v1.users.schemas import UsersInput
from src.core.models import Persons, Users
from src.core.repositories.repository import Repository
from src.core.security import generate_password_hash


class UsersRepository(Repository[Users]):
    def __init__(self, session: AsyncSession):
        super().__init__(Users, session)

    async def create_user(self, data: UsersInput) -> Users:
        try:
            stmt = insert(Persons).values({"name": data.name, "description": data.description}).returning(Persons)

            result = await self.session.execute(stmt)
            person: Persons = result.scalar_one()

            user = Users(email=data.email, password=generate_password_hash(data.password), person_uuid=person.uuid)
            self.session.add(user)

            await self.session.commit()
            await self.session.refresh(user)
            await self.session.close()

            return user
        except Exception as e:
            await self.session.rollback()
            raise e
