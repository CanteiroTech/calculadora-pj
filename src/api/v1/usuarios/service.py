"""Módulo de serviço do domínio de usuários."""

from src.api.v1.usuarios.models import User
from src.core.repository import Repository


class UsersService:
    def __init__(self):
        self.user_repository = Repository(User)

    async def get_all_users(self):
        return await self.user_repository.get_all()
