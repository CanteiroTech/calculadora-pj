import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.api.v1.persons.models import Persons
from src.core.base import Base


class User(Base):
    __tablename__ = "users"

    uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email: Mapped[str | None] = mapped_column(String, nullable=True)
    password: Mapped[str | None] = mapped_column(String, nullable=True)
    person_uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("persons.uuid"), nullable=True)

    person: Mapped["Persons"] = relationship("Persons", lazy="selectin")
