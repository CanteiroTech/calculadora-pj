from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel
from pydantic.config import ConfigDict


class PersonsSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    description: Optional[str] = ""


class PersonUpdate(BaseModel):
    uuid: UUID
    name: str
    description: Optional[str] = ""


class IncomeData(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    name: str
    description: Optional[str] = ""
    value: float
    is_salary: bool


class PersonIncome(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    income: IncomeData


class DebtData(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    name: str
    description: Optional[str] = ""
    value: float
    paid: bool
    is_credit_card: bool
    installments: Optional[int]
    installment_value: Optional[float]


class PersonDebts(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    debt: DebtData


class PartnerData(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    name: str
    description: Optional[str] = ""
    individual_incomes: Optional[List[PersonIncome]] = []
    individual_debts: Optional[List[PersonDebts]] = []


class PersonPartners(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    partner: PartnerData


class PersonsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    name: str
    description: Optional[str] = ""
    individual_incomes: Optional[List[PersonIncome]] = []
    individual_debts: Optional[List[PersonDebts]] = []
    partners: Optional[List[PersonPartners]] = []
