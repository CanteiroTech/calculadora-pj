from fastapi import APIRouter, Depends

from src.api.common.dependencies import require_admin

router = APIRouter(tags=["Administrator Routes"], dependencies=[Depends(require_admin)])


@router.get("/users")
async def get_users():
    pass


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
