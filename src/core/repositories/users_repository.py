from sqlalchemy import insert, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.v1.users.schemas import UsersInput, UsersUpdate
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

    async def update_user(self, user_uuid: str, user_data: UsersUpdate) -> Users:
        user = await self.get_by_uuid(user_uuid)

        person_data = {
            k: v for k, v in {"name": user_data.name, "description": user_data.description}.items() if v is not None
        }
        user_data_sanitized = {
            k: v for k, v in {"email": user_data.email, "password": user_data.password}.items() if v is not None
        }

        if not user:
            raise ValueError("User not found")
        stmt = update(Persons).where(Persons.uuid == user.person_uuid).values(**person_data)
        await self.session.execute(stmt)

        return await self.upsert({"uuid": user_uuid, **user_data_sanitized})
