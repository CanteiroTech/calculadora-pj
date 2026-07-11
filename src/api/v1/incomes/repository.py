from src.core.repository import Repository
from src.api.v1.incomes.models import Incomes


class IncomesRepository(Repository[Incomes]):
    def __init__(self):
        super().__init__(Incomes)
