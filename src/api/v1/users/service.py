"""Módulo de serviço do domínio de usuários."""

from typing import List
from uuid import UUID

from src.core.repositories import UsersRepository
from src.api.v1.users.schemas import UserProfile, UsersInput, UsersResponse, UsersUpdate


class UsersService:
    def __init__(self, user_repository: UsersRepository):
        self.repository = user_repository

    async def get_all_users(self) -> List[UsersResponse]:
        return [UsersResponse.model_validate(e) for e in await self.repository.get_all()]

    async def create_user(self, data: UsersInput) -> UsersResponse:
        return UsersResponse.model_validate(await self.repository.create_user(data))

    async def update_user(self, uuid: UUID, data: UsersUpdate) -> UsersResponse | None:
        return UsersResponse.model_validate(await self.repository.upsert(data.model_dump(exclude_unset=True)))

    async def delete_user(self, uuid: UUID) -> None:
        await self.repository.delete(uuid)

    async def get_user_profile(self, uuid: str) -> UserProfile | None:
        return UserProfile.model_validate(await self.repository.get_by_uuid(uuid))
