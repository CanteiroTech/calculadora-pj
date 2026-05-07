"""Common routes are root routes. Any route that does not have a business rule should be added here."""

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from src.api.common.schemas import HealthCheckResponse

router = APIRouter(tags=["Common"])


@router.get("/", response_model=HealthCheckResponse)
def healthcheck():
    return JSONResponse(content={"message": "ok"}, status_code=status.HTTP_200_OK)
