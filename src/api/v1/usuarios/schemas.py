from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class UserSchema(BaseModel):
    uuid: UUID
    email: str
    password: str


class UserResponse(BaseModel):
    uuid: UUID
    email: str


class UserPayload(BaseModel):
    email: str
    password: str


class UserUpdatePayload(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None
