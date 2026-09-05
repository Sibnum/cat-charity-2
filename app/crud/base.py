"""Базовый CRUD-класс с универсальными операциями над моделями."""
from fastapi.encoders import jsonable_encoder
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import Base


class CRUDBase:
    """Базовый CRUD-класс, описывающий универсальные методы API."""

    def __init__(self, model: type[Base]) -> None:
        """Инициализирует CRUD-объект для переданной модели."""
        self.model = model

    async def get(self, obj_id: int, session: AsyncSession):
        """Возвращает объект модели по его идентификатору."""
        db_obj = await session.execute(
            select(self.model).where(self.model.id == obj_id)
        )
        return db_obj.scalars().first()

    async def get_multi(self, session: AsyncSession):
        """Возвращает список всех объектов модели."""
        db_objs = await session.execute(select(self.model))
        return db_objs.scalars().all()

    async def create(self, obj_in, session: AsyncSession):
        """Создаёт новый объект модели из входных данных."""
        obj_in_data = obj_in.model_dump()
        db_obj = self.model(**obj_in_data)
        session.add(db_obj)
        await session.commit()
        await session.refresh(db_obj)
        return db_obj

    async def update(self, db_obj, obj_in, session: AsyncSession):
        """Обновляет переданные поля существующего объекта модели."""
        obj_data = jsonable_encoder(db_obj)
        update_data = obj_in.model_dump(exclude_unset=True)
        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        session.add(db_obj)
        await session.commit()
        await session.refresh(db_obj)
        return db_obj

    async def remove(self, db_obj, session: AsyncSession):
        """Удаляет объект модели из базы данных."""
        await session.delete(db_obj)
        await session.commit()
        return db_obj
