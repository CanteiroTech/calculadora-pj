from src.core.repositories.users_repository import UsersRepository
from src.core.security import check_password_hash


class CommonServices:
    def __init__(self, users_repo: UsersRepository):
        self.user_repo = users_repo

    async def check_user_password(self, email: str, password: str):
        user = await self.user_repo.get_one_by_dict({"email": email})
        if not user:
            raise PermissionError("User not found")
        if user.password and not check_password_hash(password, user.password):
            raise PermissionError("Invalid password")
