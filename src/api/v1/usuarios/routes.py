from typing import List

from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_current_user
from src.api.v1.usuarios.schemas import UserResponse
from src.api.v1.usuarios.service import UsersService

router = APIRouter(tags=["usuarios"])


@router.get("/", response_model=List[UserResponse])
async def listar_usuarios(_=Depends(get_current_user)):
    return await UsersService().get_all_users()
