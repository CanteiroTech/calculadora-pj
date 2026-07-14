from uuid import UUID

from pydantic import BaseModel


class DecodedToken(BaseModel):
    sub: str
    iat: int
    exp: int


class HealthCheckResponse(BaseModel):
    message: str = "ok"


class LoggedUser(BaseModel):
    uuid: UUID
    email: str
    person_uuid: UUID
