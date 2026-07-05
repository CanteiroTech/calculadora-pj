"""Módulo de serviço do domínio de usuários."""

from typing import List
from uuid import UUID

from src.api.v1.usuarios.models import User
from src.api.v1.usuarios.schemas import UserPayload, UserUpdatePayload
from src.core.repository import Repository


class UsersService:
    def __init__(self):
        self.user_repository = Repository(User)

    async def get_all_users(self) -> List[User]:
        return await self.user_repository.get_all()

    async def create_user(self, data: UserPayload) -> User:
        return await self.user_repository.insert(User(**data.model_dump()))

    async def update_user(self, uuid: UUID, data: UserUpdatePayload) -> User | None:
        return await self.user_repository.upsert(User(uuid=uuid, **data.model_dump(exclude_unset=True)))

    async def delete_user(self, uuid: UUID) -> None:
        await self.user_repository.delete(uuid)
