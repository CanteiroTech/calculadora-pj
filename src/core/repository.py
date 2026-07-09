from typing import Generic, List, Type, TypeVar
from uuid import UUID

from sqlalchemy import select

from src.core.database import async_session_factory

Model = TypeVar("Model")


class Repository(Generic[Model]):
    def __init__(self, model: Type[Model]):
        self.model = model
        self.session = async_session_factory()

    async def get_all(self) -> List[Model]:
        stmt = select(self.model)
        result = await self.session.execute(stmt)
        data = result.scalars().all()
        return list(data)

    async def get_one_by_dict(self, filters: dict) -> Model | None:
        stmt = select(self.model).filter_by(**filters)
        try:
            result = await self.session.execute(stmt)
            return result.scalars().first()
        except Exception as e:
            print(e)
            raise e

    async def insert(self, data: Model) -> Model:
        self.session.add(data)
        await self.session.commit()
        await self.session.refresh(data)
        return data

    async def bulk_insert(self, data: List[Model]) -> List[Model]:
        self.session.add_all(data)
        await self.session.commit()
        for item in data:
            await self.session.refresh(item)
        return data

    async def upsert(self, data: Model) -> Model:
        merged_obj = await self.session.merge(data)
        await self.session.commit()
        return merged_obj

    async def delete(self, uuid: UUID) -> None:
        data = await self.get_one_by_dict({"uuid": uuid})
        if data:
            await self.session.delete(data)
            await self.session.commit()
