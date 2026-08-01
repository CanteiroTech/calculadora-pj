from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class Person(BaseModel):
    model_config = {"from_attributes": True}

    name: str
    description: Optional[str] = ""


class UsersSchema(BaseModel):
    uuid: UUID
    email: str
    password: str
    person_uuid: Optional[UUID] = None
    person: Optional[Person] = None


class UsersResponse(BaseModel):
    model_config = {"from_attributes": True}

    uuid: UUID
    email: str
    person: Optional[Person] = None


class UsersInput(BaseModel):
    name: str
    description: Optional[str] = ""
    email: str
    password: str


class UsersUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None


class UserProfile(BaseModel):
    model_config = {"from_attributes": True}

    uuid: UUID
    email: str
    person: Optional[Person] = None
    total_incomes: float
    total_expenses: float
