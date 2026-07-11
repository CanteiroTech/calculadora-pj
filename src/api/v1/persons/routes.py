from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_decoded_token
from src.api.v1.persons.schemas import PersonsResponse, PersonsSchema, PersonUpdate
from src.api.v1.persons.services import PersonsService

router = APIRouter(tags=["persons"])


@router.get("/", response_model=List[PersonsResponse])
async def get_all_persons(_=Depends(get_decoded_token), service=Depends(PersonsService)):
    return await service.get_all_persons()


@router.post("/", response_model=PersonsResponse)
async def create_person(
    data: PersonsSchema, _=Depends(get_decoded_token), service: PersonsService = Depends(PersonsService)
):
    return await service.create_person(data)


@router.patch("/", response_model=PersonsResponse)
async def update_person(
    data: PersonUpdate, _=Depends(get_decoded_token), service: PersonsService = Depends(PersonsService)
):
    return await service.update_person(data)


@router.delete("/{uuid}")
async def delete_person(uuid: UUID, _=Depends(get_decoded_token), service: PersonsService = Depends(PersonsService)):
    return await service.delete_person(uuid)
