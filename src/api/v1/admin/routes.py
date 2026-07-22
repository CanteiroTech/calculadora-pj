from fastapi import APIRouter, Depends

from src.api.common.dependencies import require_admin
from src.api.v1.admin.dependencies import get_admin_service
from src.api.v1.admin.schemas import (
    AdminPartnersResponse,
    AdminPartnersUpdate,
    AdminPersonResponse,
    AdminUsersInput,
    AdminUsersResponse,
)
from src.api.v1.admin.service import AdminService
from src.core.enums.user_roles_enum import UserRolesEnum

router = APIRouter(tags=["Administrator Routes"], dependencies=[Depends(require_admin)])


@router.get("/users", response_model=list[AdminUsersResponse])
async def get_users(service: AdminService = Depends(get_admin_service)):
    return await service.get_users()


@router.post("/users")
async def create_user(
    user_type: UserRolesEnum, data: AdminUsersInput, service: AdminService = Depends(get_admin_service)
):
    return await service.create_user(user_type, data)


@router.patch("/users/{uuid}", response_model=AdminUsersResponse)
async def update_user(uuid: str, data: AdminUsersInput, service: AdminService = Depends(get_admin_service)):
    return await service.update_user(uuid, data)


@router.delete("/users/{uuid}")
async def delete_user(uuid: str, service: AdminService = Depends(get_admin_service)):
    return await service.delete_user(uuid)


@router.get("/partners", response_model=list[AdminPartnersResponse])
async def get_partners(service: AdminService = Depends(get_admin_service)):
    return await service.get_all_partners()


@router.patch("/partners/{partner_uuid}", response_model=AdminPersonResponse)
async def update_partner(
    partner_uuid: str, data: AdminPartnersUpdate, service: AdminService = Depends(get_admin_service)
):
    return await service.update_partner(partner_uuid, data)


@router.delete("/partners/{partner_uuid}")
async def delete_partner(partner_uuid: str, service: AdminService = Depends(get_admin_service)):
    return await service.delete_partner(partner_uuid)
