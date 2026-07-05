from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class UserSchema(BaseModel):
    uuid: UUID
    name: str
    email: str
    password: str


class UserResponse(BaseModel):
    uuid: UUID
    name: str
    email: str


class UserPayload(BaseModel):
    name: str
    email: str
    password: str


class UserUpdatePayload(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
