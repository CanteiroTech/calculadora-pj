from typing import Optional
from uuid import UUID

from pydantic import BaseModel
from pydantic.config import ConfigDict


class IncomeSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    name: str
    description: Optional[str] = ""
    value: float
    is_salary: bool


class IncomeInput(BaseModel):
    name: str
    description: Optional[str] = ""
    value: float
    is_salary: Optional[bool] = False


class IncomeUpdate(BaseModel):
    uuid: Optional[UUID] = None
    name: str
    description: Optional[str] = ""
    value: float
    is_salary: bool
