import uuid
from typing import Text

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.api.v1.debts.models import Debts
from src.api.v1.incomes.models import Incomes
from src.core.base import Base


class Persons(Base):
    __tablename__ = "persons"

    uuid: Mapped[UUID] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[Text] = mapped_column(String, nullable=True)

    individual_incomes: Mapped[list["PersonsIncomes"]] = relationship(
        "PersonsIncomes", back_populates="person", lazy="selectin"
    )
    individual_debts: Mapped[list["PersonsDebts"]] = relationship(
        "PersonsDebts", back_populates="person", lazy="selectin"
    )
    partners: Mapped[list["PersonsPartners"]] = relationship(
        "PersonsPartners", foreign_keys="[PersonsPartners.person_uuid]", back_populates="person", lazy="selectin"
    )


class PersonsPartners(Base):
    __tablename__ = "persons_partners"

    uuid: Mapped[UUID] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    person_uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("persons.uuid"), nullable=False)
    partner_uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("persons.uuid"), nullable=False)

    person: Mapped["Persons"] = relationship("Persons", foreign_keys=[person_uuid], back_populates="partners")
    partner: Mapped["Persons"] = relationship("Persons", foreign_keys=[partner_uuid], lazy="joined")


class PersonsIncomes(Base):
    __tablename__ = "persons_incomes"

    uuid: Mapped[UUID] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    person_uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("persons.uuid"), nullable=False)
    income_uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("incomes.uuid"), nullable=False)

    person: Mapped["Persons"] = relationship("Persons", back_populates="individual_incomes")
    income: Mapped["Incomes"] = relationship("Incomes", lazy="joined")


class PersonsDebts(Base):
    __tablename__ = "persons_debts"

    uuid: Mapped[UUID] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    person_uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("persons.uuid"), nullable=False)
    debt_uuid: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("debts.uuid"), nullable=False)

    person: Mapped["Persons"] = relationship("Persons", back_populates="individual_debts")
    debt: Mapped["Debts"] = relationship("Debts", lazy="joined")
