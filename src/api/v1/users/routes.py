from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_logged_user, require_basic_user
from src.api.common.schemas import LoggedUser
from src.api.v1.users.dependencies import get_users_service
from src.api.v1.users.schemas import UserProfile, UsersResponse, UsersUpdate
from src.api.v1.users.service import UsersService

router = APIRouter(tags=["Users"], dependencies=[Depends(require_basic_user)])


@router.get("/profile", response_model=UserProfile)
async def get_user_profile(
    user: LoggedUser = Depends(get_logged_user),
    service: UsersService = Depends(get_users_service),
):
    return await service.get_user_profile(user.uuid)


@router.patch("/profile")
async def atualizar_usuario(
    data: UsersUpdate,
    user: LoggedUser = Depends(get_logged_user),
    service: UsersService = Depends(get_users_service),
) -> UsersResponse | None:
    return await service.update_user(user.uuid, data)
