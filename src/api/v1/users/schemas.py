from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class Person(BaseModel):
    model_config = {"from_attributes": True}

    name: str
    description: Optional[str] = ""


class UserSchema(BaseModel):
    uuid: UUID
    email: str
    password: str
    person_uuid: Optional[UUID] = None
    person: Optional[Person] = None


class UserResponse(BaseModel):
    model_config = {"from_attributes": True}

    uuid: UUID
    email: str
    person: Optional[Person] = None


class UserInput(BaseModel):
    name: str
    description: Optional[str] = ""
    email: str
    password: str


class UserUpdate(BaseModel):
    uuid: Optional[UUID] = None
    email: Optional[str] = None
    password: Optional[str] = None
