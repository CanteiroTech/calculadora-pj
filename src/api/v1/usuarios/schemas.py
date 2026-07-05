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
