from typing import Generic, List, Type, TypeVar

from sqlalchemy import select

from src.core.database import async_session_factory

Model = TypeVar("Model")


class Repository(Generic[Model]):
    def __init__(self, model: Type[Model]):
        self.model = model
        self.session = async_session_factory()

    async def get_all(self) -> List[Model]:
        async with self.session as session:
            stmt = select(self.model)
            result = await session.execute(stmt)
            data = result.scalars().all()
            return list(data)

    async def get_one_by_dict(self, filters: dict) -> Model | None:
        async with self.session as session:
            stmt = select(self.model).filter_by(**filters)
            result = await session.execute(stmt)
            data = result.scalars().first()
            return data
