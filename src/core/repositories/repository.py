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
        async with self.session as db:
            result = await db.execute(stmt)
            return list(result.scalars().all())

    async def get_one_by_dict(self, filters: dict) -> Model | None:
        stmt = select(self.model).filter_by(**filters)
        try:
            async with self.session as db:
                result = await db.execute(stmt)
                return result.scalars().first()
        except Exception as e:
            print(e)
            raise e

    async def get_by_uuid(self, uuid: UUID | str) -> Model | None:
        return await self.get_one_by_dict({"uuid": uuid})

    async def insert(self, data: dict) -> Model:
        model_obj = self.model(**data)
        async with self.session as db:
            db.add(model_obj)
            await db.flush()
            await db.refresh(model_obj)
            await db.commit()
        return model_obj

    async def bulk_insert(self, data: List[Model]) -> List[Model]:
        async with self.session as db:
            db.add_all(data)
            await db.flush()
            for item in data:
                await db.refresh(item)
            await db.commit()
        return data

    async def upsert(self, data: dict) -> Model:
        async with self.session as db:
            model_obj = self.model(**data)
            merged_obj = await db.merge(model_obj)
            await db.flush()
            await db.refresh(merged_obj)
            await db.commit()
        return merged_obj

    async def delete(self, uuid: str) -> None:
        async with self.session as db:
            data = await self.get_by_uuid(uuid)
            if data:
                await db.delete(data)
                await db.flush()
                await db.commit()
