import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import Enum

from src.api.v1.persons.models import Persons
from src.core.base import Base
from src.api.v1.users.enums import UserRolesEnum


class User(Base):
    __tablename__ = "users"

    uuid: Mapped[UUID] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email: Mapped[str | None] = mapped_column(String, nullable=True)
    password: Mapped[str | None] = mapped_column(String, nullable=True)
    person_uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("persons.uuid"), nullable=True)
    role: Mapped[UserRolesEnum] = mapped_column(Enum(UserRolesEnum), default=UserRolesEnum.USER.value)

    person: Mapped["Persons"] = relationship("Persons", lazy="selectin")
