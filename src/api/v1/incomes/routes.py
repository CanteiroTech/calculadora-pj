from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_logged_user
from src.api.v1.incomes.schemas import IncomeInput, IncomeSchema, IncomeUpdate
from src.api.v1.incomes.services import IncomesService

router = APIRouter(tags=["Incomes"])


@router.get("/")
async def get_incomes(
    user=Depends(get_logged_user), service: IncomesService = Depends(IncomesService)
) -> List[IncomeSchema]:
    print(user)
    return await service.get_incomes()


@router.post("/", response_model=IncomeSchema)
async def create_income(
    data: IncomeInput, user=Depends(get_logged_user), service: IncomesService = Depends(IncomesService)
) -> IncomeSchema:
    return await service.create_income(data, user)


@router.post("/partner/{partner_uuid}", response_model=IncomeSchema)
async def create_partner_income(
    partner_uuid: UUID,
    data: IncomeInput,
    user=Depends(get_logged_user),
    service: IncomesService = Depends(IncomesService),
) -> IncomeSchema:
    return await service.create_partner_income(partner_uuid, data, user)


@router.patch("/{uuid}", response_model=IncomeSchema)
async def update_income(
    data: IncomeUpdate, user=Depends(get_logged_user), service: IncomesService = Depends(IncomesService)
) -> IncomeSchema:
    print(user)
    return await service.update_income(data)


@router.delete("/{uuid}")
async def delete_income(
    uuid: UUID, user=Depends(get_logged_user), service: IncomesService = Depends(IncomesService)
) -> None:
    print(user)
    return await service.delete_income(uuid)
