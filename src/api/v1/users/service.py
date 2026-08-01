"""Módulo de serviço do domínio de usuários."""

from src.api.v1.users.schemas import UserProfile, UsersResponse, UsersUpdate
from src.core.repositories import UsersRepository
from src.core.security import generate_password_hash


class UsersService:
    def __init__(self, user_repository: UsersRepository):
        self.repository = user_repository

    async def get_user_profile(self, uuid: str) -> UserProfile | None:
        return UserProfile.model_validate(await self.repository.get_by_uuid(uuid))

    async def update_user(self, uuid: str, data: UsersUpdate) -> UsersResponse | None:
        if data.password:
            data.password = generate_password_hash(data.password)
        return UsersResponse.model_validate(await self.repository.update_user(uuid, data))
