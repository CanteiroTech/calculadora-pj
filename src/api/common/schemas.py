from typing import List, Optional

from pydantic import BaseModel

from src.api.v1.persons.schemas import PartnerData


class HealthCheckResponse(BaseModel):
    message: str = "ok"


class LoggedUser(BaseModel):
    uuid: str
    email: str
    person_uuid: Optional[str] = None
    role: str
    partners: Optional[List[PartnerData]] = []
