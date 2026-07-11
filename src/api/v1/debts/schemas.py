from typing import Optional
from uuid import UUID

from pydantic import BaseModel
from pydantic.config import ConfigDict


class DebtsSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    name: str
    description: Optional[str] = ""
    value: float
    paid: Optional[bool] = False
    is_credit_card: Optional[bool] = False
    installments: Optional[int] = 1
    installment_value: Optional[float] = 0.0


class DebtsInput(BaseModel):
    name: str
    description: Optional[str] = ""
    value: float
    paid: Optional[bool] = False
    is_credit_card: Optional[bool] = False
    installments: Optional[int] = 1
    installment_value: Optional[float] = 0.0


class DebtsUpdate(BaseModel):
    uuid: Optional[UUID] = None
    name: Optional[str] = None
    description: Optional[str] = None
    value: Optional[float] = None
    paid: Optional[bool] = None
    is_credit_card: Optional[bool] = None
    installments: Optional[int] = None
    installment_value: Optional[float] = None
