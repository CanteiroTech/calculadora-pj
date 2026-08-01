import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import Enum

from src.core.base import Base
from src.core.enums import UserRolesEnum
from src.core.models import Persons


class Users(Base):
    __tablename__ = "users"

    uuid: Mapped[UUID] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email: Mapped[str | None] = mapped_column(String, nullable=True)
    password: Mapped[str | None] = mapped_column(String, nullable=True)
    person_uuid: Mapped[UUID] = mapped_column(String(36), ForeignKey("persons.uuid"), nullable=True)
    role: Mapped[UserRolesEnum] = mapped_column(Enum(UserRolesEnum), default=UserRolesEnum.USER)

    person: Mapped["Persons"] = relationship("Persons", lazy="selectin", cascade="delete")

    @property
    def total_incomes(self) -> float:
        return sum(income.income.value for income in self.person.individual_incomes)

    @property
    def total_expenses(self) -> float:
        return sum(debt.debt.value for debt in self.person.individual_debts)
