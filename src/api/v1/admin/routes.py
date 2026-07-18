from fastapi import APIRouter, Depends

from src.api.common.dependencies import require_admin
from src.api.v1.admin.dependencies import get_admin_service
from src.api.v1.admin.schemas import AdminUsersResponse
from src.api.v1.admin.service import AdminService

router = APIRouter(tags=["Administrator Routes"], dependencies=[Depends(require_admin)])


@router.get("/users", response_model=list[AdminUsersResponse])
async def get_users(service: AdminService = Depends(get_admin_service)):
    return await service.get_users()


@router.post("/users")
async def create_user():
    pass


@router.patch("/users")
async def update_user():
    pass


@router.delete("/users")
async def delete_user():
    pass


@router.get("/partners")
async def get_partners():
    pass


@router.patch("/partners")
async def update_partner():
    pass


@router.delete("/partners")
async def delete_partner():
    pass
