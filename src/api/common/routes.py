"""Common routes are root routes. Any route that does not have a business rule should be added here."""

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from typing_extensions import Annotated

from src.api.common.dependencies import get_common_service
from src.api.common.schemas import HealthCheckResponse
from src.api.common.services import CommonServices
from src.core.security import encode_token

router = APIRouter(tags=["Common"])


@router.get("/", response_model=HealthCheckResponse)
def healthcheck():
    return JSONResponse(content={"message": "ok"}, status_code=status.HTTP_200_OK)


@router.post("/login")
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends(OAuth2PasswordRequestForm)],
    services: Annotated[CommonServices, Depends(get_common_service)],
):
    try:
        await services.check_user_password(form_data.username, form_data.password)
        access_token = encode_token({"sub": form_data.username})
        return JSONResponse(
            content={"access_token": access_token, "token_type": "Bearer"}, status_code=status.HTTP_200_OK
        )
    except Exception as e:
        return JSONResponse(content={"message": str(e)}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
