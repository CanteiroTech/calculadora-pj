from typing import List
from uuid import UUID

from pydantic import BaseModel

from src.api.v1.persons.schemas import PartnerData


class HealthCheckResponse(BaseModel):
    message: str = "ok"


class LoggedUser(BaseModel):
    uuid: UUID
    email: str
    person_uuid: UUID
    partners: List[PartnerData]
