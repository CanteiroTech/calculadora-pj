import uuid
from typing import Text

from sqlalchemy import Float, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Boolean

from src.core.base import Base


class Incomes(Base):
    __tablename__ = "incomes"

    uuid: Mapped[UUID] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[Text] = mapped_column(String, nullable=True)
    value: Mapped[float] = mapped_column(Float, nullable=False)
    is_salary: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
