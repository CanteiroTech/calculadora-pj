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
