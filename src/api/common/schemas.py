from pydantic import BaseModel


class DecodedToken(BaseModel):
    sub: str
    iat: int
    exp: int


class HealthCheckResponse(BaseModel):
    message: str = "ok"
