from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_decoded_token
from src.api.common.schemas import DecodedToken
from src.api.v1.users.schemas import UserInput, UserResponse, UserUpdate
from src.api.v1.users.service import UsersService

router = APIRouter(tags=["Users"])


@router.get("/", response_model=List[UserResponse])
async def listar_usuarios(_: DecodedToken = Depends(get_decoded_token), service: UsersService = Depends(UsersService)):
    return await service.get_all_users()


@router.post("/", response_model=UserResponse)
async def criar_usuario(
    data: UserInput, _: DecodedToken = Depends(get_decoded_token), service: UsersService = Depends(UsersService)
) -> UserResponse:
    return await service.create_user(data)


@router.patch("/{uuid}")
async def atualizar_usuario(
    uuid: UUID,
    user: UserUpdate,
    _: DecodedToken = Depends(get_decoded_token),
    service: UsersService = Depends(UsersService),
) -> UserResponse | None:
    return await service.update_user(uuid, user)


@router.delete("/{uuid}")
async def deletar_usuario(
    uuid: UUID, _: DecodedToken = Depends(get_decoded_token), service: UsersService = Depends(UsersService)
) -> None:
    return await service.delete_user(uuid)
