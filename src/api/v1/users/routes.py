from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_logged_user, require_basic_user
from src.api.common.schemas import LoggedUser
from src.api.v1.users.dependencies import get_users_service
from src.api.v1.users.schemas import UserProfile, UsersInput, UsersResponse, UsersUpdate
from src.api.v1.users.service import UsersService

router = APIRouter(tags=["Users"], dependencies=[Depends(require_basic_user)])


@router.get("/", response_model=List[UsersResponse])
async def listar_usuarios(
    user: LoggedUser = Depends(get_logged_user), service: UsersService = Depends(get_users_service)
):
    return await service.get_all_users()


@router.post("/", response_model=UsersResponse)
async def criar_usuario(
    data: UsersInput, user: LoggedUser = Depends(get_logged_user), service: UsersService = Depends(get_users_service)
) -> UsersResponse:
    return await service.create_user(data)


@router.get("/profile", response_model=UserProfile)
async def get_user_profile(
    user: LoggedUser = Depends(get_logged_user),
    service: UsersService = Depends(get_users_service),
):
    return await service.get_user_profile(user.uuid)


@router.patch("/{uuid}")
async def atualizar_usuario(
    uuid: UUID,
    data: UsersUpdate,
    user: LoggedUser = Depends(get_logged_user),
    service: UsersService = Depends(get_users_service),
) -> UsersResponse | None:
    return await service.update_user(uuid, data)


@router.delete("/{uuid}")
async def deletar_usuario(
    uuid: UUID, user: LoggedUser = Depends(get_logged_user), service: UsersService = Depends(get_users_service)
) -> None:
    return await service.delete_user(uuid)
