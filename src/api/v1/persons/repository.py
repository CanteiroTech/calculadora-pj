from src.api.v1.persons.models import Persons
from src.core.repository import Repository


class PersonsRepository(Repository[Persons]):
    def __init__(self):
        super().__init__(Persons)
