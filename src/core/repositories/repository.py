from typing import Generic, List, Type, TypeVar
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

Model = TypeVar("Model")


class Repository(Generic[Model]):
    def __init__(self, model: Type[Model], session: AsyncSession):
        self.model = model
        self.session = session

    async def get_all(self) -> List[Model]:
        stmt = select(self.model)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_one_by_dict(self, filters: dict) -> Model | None:
        stmt = select(self.model).filter_by(**filters)
        try:
            result = await self.session.execute(stmt)
            return result.scalars().first()
        except Exception as e:
            print(e)
            raise e

    async def get_by_uuid(self, uuid: UUID | str) -> Model | None:
        return await self.get_one_by_dict({"uuid": uuid})

    async def insert(self, data: dict) -> Model:
        model_obj = self.model(**data)
        self.session.add(model_obj)
        await self.session.flush()
        await self.session.refresh(model_obj)
        return model_obj

    async def bulk_insert(self, data: List[Model]) -> List[Model]:
        self.session.add_all(data)
        await self.session.flush()
        for item in data:
            await self.session.refresh(item)
        return data

    async def upsert(self, data: dict) -> Model:
        model_obj = self.model(**data)
        merged_obj = await self.session.merge(model_obj)
        await self.session.flush()
        return merged_obj

    async def delete(self, uuid: UUID) -> None:
        data = await self.get_by_uuid(uuid)
        if data:
            await self.session.delete(data)
            await self.session.flush()
