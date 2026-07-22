from pydantic import BaseModel
from typing_extensions import Optional


class AdminPersonResponse(BaseModel):
    uuid: str
    name: str
    description: str


class AdminUsersResponse(BaseModel):
    uuid: str
    email: str
    role: str
    person: Optional[AdminPersonResponse] = None


class AdminUsersInput(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    email: str
    password: str


class AdminPartnersResponse(BaseModel):
    person_uuid: Optional[str]
    partner: Optional[AdminPersonResponse]


class AdminPartnersUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
