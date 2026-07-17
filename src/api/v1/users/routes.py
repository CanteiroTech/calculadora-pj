from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_logged_user, require_basic_user
from src.api.common.schemas import LoggedUser
from src.api.v1.users.schemas import UserInput, UserResponse, UserUpdate
from src.api.v1.users.service import UsersService

router = APIRouter(tags=["Users"], dependencies=[Depends(require_basic_user)])


@router.get("/", response_model=List[UserResponse])
async def listar_usuarios(user: LoggedUser = Depends(get_logged_user), service: UsersService = Depends(UsersService)):
    return await service.get_all_users()


@router.post("/", response_model=UserResponse)
async def criar_usuario(
    data: UserInput, user: LoggedUser = Depends(get_logged_user), service: UsersService = Depends(UsersService)
) -> UserResponse:
    return await service.create_user(data)


@router.patch("/{uuid}")
async def atualizar_usuario(
    uuid: UUID,
    data: UserUpdate,
    user: LoggedUser = Depends(get_logged_user),
    service: UsersService = Depends(UsersService),
) -> UserResponse | None:
    return await service.update_user(uuid, data)


@router.delete("/{uuid}")
async def deletar_usuario(
    uuid: UUID, user: LoggedUser = Depends(get_logged_user), service: UsersService = Depends(UsersService)
) -> None:
    return await service.delete_user(uuid)
