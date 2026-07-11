from src.api.v1.debts.models import Debts
from src.core.repository import Repository


class DebtsRepository(Repository[Debts]):
    def __init__(self):
        super().__init__(Debts)
