from src.api.v1.usuarios.models import User
from src.core.repository import Repository
from src.core.security import check_password_hash


class CommonServices:
    def __init__(self):
        self.user_repository = Repository(User)

    async def check_user_password(self, email: str, password: str):
        user = await self.user_repository.get_one_by_dict({"email": email})
        if not user:
            raise PermissionError("User not found")
        if user.password and not check_password_hash(password, user.password):
            raise PermissionError("Invalid password")
