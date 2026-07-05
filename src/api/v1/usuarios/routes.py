from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_current_user
from src.api.v1.usuarios.schemas import UserPayload, UserResponse, UserUpdatePayload
from src.api.v1.usuarios.service import UsersService

router = APIRouter(tags=["Usuários"])


@router.get("/", response_model=List[UserResponse])
async def listar_usuarios(_=Depends(get_current_user)):
    return await UsersService().get_all_users()


@router.post("/")
async def criar_usuario(user: UserPayload, _=Depends(get_current_user)) -> UserResponse:
    return UserResponse(**(await UsersService().create_user(user)).__dict__)


@router.patch("/{uuid}")
async def atualizar_usuario(uuid: UUID, user: UserUpdatePayload, _=Depends(get_current_user)) -> UserResponse | None:
    return UserResponse(**(await UsersService().update_user(uuid, user)).__dict__)


@router.delete("/{uuid}")
async def deletar_usuario(uuid: UUID, _=Depends(get_current_user)) -> None:
    return await UsersService().delete_user(uuid)
