"""Módulo de serviço do domínio de usuários."""

from typing import List
from uuid import UUID

from src.api.v1.users.repository import UsersRepository
from src.api.v1.users.schemas import UserInput, UserResponse, UserUpdate


class UsersService:
    def __init__(self):
        self.repository = UsersRepository()

    async def get_all_users(self) -> List[UserResponse]:
        return [UserResponse.model_validate(e) for e in await self.repository.get_all()]

    async def create_user(self, data: UserInput) -> UserResponse:
        return UserResponse.model_validate(await self.repository.create_user(data))

    async def update_user(self, uuid: UUID, data: UserUpdate) -> UserResponse | None:
        return UserResponse.model_validate(await self.repository.upsert(data.model_dump(exclude_unset=True)))

    async def delete_user(self, uuid: UUID) -> None:
        await self.repository.delete(uuid)
