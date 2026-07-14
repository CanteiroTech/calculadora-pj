from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends

from src.api.common.dependencies import get_logged_user
from src.api.common.schemas import LoggedUser
from src.api.v1.persons.schemas import PersonsResponse, PersonsSchema, PersonUpdate
from src.api.v1.persons.services import PersonsService

router = APIRouter(tags=["Persons"])


@router.get("/", response_model=List[PersonsResponse])
async def get_all_persons(user: LoggedUser = Depends(get_logged_user), service=Depends(PersonsService)):
    print(user)
    return await service.get_all_persons()


@router.post("/", response_model=PersonsResponse)
async def create_partner(
    data: PersonsSchema, user: LoggedUser = Depends(get_logged_user), service: PersonsService = Depends(PersonsService)
):
    print(user)
    return await service.create_partner(data, user)


@router.patch("/", response_model=PersonsResponse)
async def update_person(
    data: PersonUpdate, user: LoggedUser = Depends(get_logged_user), service: PersonsService = Depends(PersonsService)
):
    print(user)
    return await service.update_person(data)


@router.delete("/{uuid}")
async def delete_person(
    uuid: UUID, user: LoggedUser = Depends(get_logged_user), service: PersonsService = Depends(PersonsService)
):
    print(user)
    return await service.delete_person(uuid)
