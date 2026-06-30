import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base import Base


class User(Base):
    __tablename__ = "users"

    uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str | None] = mapped_column(String, nullable=True)
    email: Mapped[str | None] = mapped_column(String, nullable=True)
    password: Mapped[str | None] = mapped_column(String, nullable=True)

    dependents: Mapped[list["UserDependent"]] = relationship(
        "UserDependent",
        foreign_keys="[UserDependent.user_uuid]",
        back_populates="user",
        cascade="all, delete-orphan",
    )


class UserDependent(Base):
    __tablename__ = "user_dependents"

    uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_uuid: Mapped[UUID | None] = mapped_column(ForeignKey("users.uuid"), nullable=True)
    user_dependent_uuid: Mapped[UUID | None] = mapped_column(ForeignKey("users.uuid"), nullable=True)

    user: Mapped["User"] = relationship("User", foreign_keys=[user_uuid], back_populates="dependents")

    dependent_user: Mapped["User"] = relationship("User", foreign_keys=[user_dependent_uuid])
