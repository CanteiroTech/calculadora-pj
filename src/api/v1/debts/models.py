import uuid
from typing import Text

from sqlalchemy import Boolean, Float, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Integer

from src.core.base import Base


class Debts(Base):
    __tablename__ = "debts"

    uuid: Mapped[UUID] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[Text] = mapped_column(String, nullable=True)
    value: Mapped[float] = mapped_column(Float, nullable=False)
    paid: Mapped[bool] = mapped_column(Boolean, default=False)
    is_credit_card: Mapped[bool] = mapped_column(Boolean, default=False)
    installments: Mapped[int] = mapped_column(Integer, nullable=True)
    installment_value: Mapped[float] = mapped_column(Float, nullable=True)
