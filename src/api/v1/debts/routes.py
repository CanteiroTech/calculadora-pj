from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_decoded_token
from src.api.common.schemas import DecodedToken
from src.api.v1.debts.schemas import DebtsInput, DebtsSchema, DebtsUpdate
from src.api.v1.debts.services import DebtsService

router = APIRouter(tags=["debts"])


@router.get("/", response_model=List[DebtsSchema])
async def get_debts(user=Depends(get_decoded_token), service: DebtsService = Depends(DebtsService)):
    print(user)
    return await service.get_all()


@router.post("/", response_model=DebtsSchema)
async def create_debt(
    data: DebtsInput, token: DecodedToken = Depends(get_decoded_token), service: DebtsService = Depends(DebtsService)
):
    return await service.create_debt(token.sub, data)


@router.patch("/", response_model=DebtsSchema)
async def update_debt(
    data: DebtsUpdate, user=Depends(get_decoded_token), service: DebtsService = Depends(DebtsService)
):
    print(user)
    return await service.update_debt(data)


@router.delete("/{uuid}")
async def delete_debt(uuid: UUID, user=Depends(get_decoded_token), service: DebtsService = Depends(DebtsService)):
    print(user)
    return await service.delete_debt(uuid)
