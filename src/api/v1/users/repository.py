from sqlalchemy import insert

from src.api.v1.persons.models import Persons
from src.api.v1.users.models import User
from src.api.v1.users.schemas import UserInput
from src.core.repository import Repository
from src.core.security import generate_password_hash


class UsersRepository(Repository[User]):
    def __init__(self):
        super().__init__(User)

    async def create_user(self, data: UserInput) -> User:
        try:
            stmt = insert(Persons).values({"name": data.name, "description": data.description}).returning(Persons)

            result = await self.session.execute(stmt)
            person: Persons = result.scalar_one()

            user = User(email=data.email, password=generate_password_hash(data.password), person_uuid=person.uuid)
            self.session.add(user)

            await self.session.commit()
            await self.session.refresh(user)

            return user
        except Exception as e:
            await self.session.rollback()
            raise e
