from src.core.repositories import PersonsRepository, UsersRepository


class AdminService:
    def __init__(self, user_repo: UsersRepository, persons_repo: PersonsRepository):
        self.user_repo = user_repo
        self.persons_repo = persons_repo

    async def get_users(self):
        return await self.user_repo.get_all()
