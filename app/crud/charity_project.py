"""CRUD-операции для целевых проектов."""
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.charity_project import CharityProject
from app.schemas.charity_project import (CharityProjectCreate,
                                         CharityProjectUpdate)
from app.services.investition import invest


class CharityProjectCRUD(CRUDBase):
    """Класс описывающий методы CRUD для целевого проекта."""

    async def get_project_by_name(
            self,
            project_name: str,
            session: AsyncSession,
    ) -> CharityProject | None:
        """Возвращает проект по имени или None, если он не найден."""
        db_project = await session.execute(
            select(CharityProject).where(CharityProject.name == project_name)
        )
        return db_project.scalars().first()

    async def create(
            self,
            obj_in: CharityProjectCreate,
            session: AsyncSession,
    ):
        """Создаёт проект и запускает процесс инвестирования."""
        project = await self.get_project_by_name(obj_in.name, session)
        if project is not None:
            raise ValueError('Проект с таким именем уже существует.')
        obj_in_data = obj_in.model_dump()
        db_obj: CharityProject = CharityProject(**obj_in_data)
        session.add(db_obj)
        await invest(db_obj, session)
        await session.refresh(db_obj)
        return db_obj

    async def update(
            self,
            db_obj: CharityProject,
            obj_in: CharityProjectUpdate,
            session: AsyncSession,
    ):
        """Обновляет проект и закрывает его при полном сборе средств."""
        if db_obj.fully_invested:
            raise ValueError('Закрытый проект нельзя редактировать.')
        if obj_in.name is not None and obj_in.name != db_obj.name:
            project = await self.get_project_by_name(obj_in.name, session)
            if project is not None:
                raise ValueError('Проект с таким именем уже существует.')
        if (
            obj_in.full_amount is not None
            and obj_in.full_amount < db_obj.invested_amount
        ):
            raise ValueError(
                'Нельзя установить требуемую сумму меньше уже внесённой.'
            )
        updated_project = await super().update(db_obj, obj_in, session)
        if updated_project.full_amount == updated_project.invested_amount:
            updated_project.fully_invested = True
            updated_project.close_date = datetime.now()
            await session.commit()
            await session.refresh(updated_project)
        return updated_project

    async def remove(
            self,
            db_obj: CharityProject,
            session: AsyncSession,
    ):
        """Удаляет проект, если в него ещё не были внесены средства."""
        if db_obj.invested_amount > 0:
            raise ValueError(
                'В проект были внесены средства, не подлежит удалению!'
            )
        if db_obj.fully_invested:
            raise ValueError(
                'Закрытый проект не подлежит удалению!'
            )
        return await super().remove(db_obj, session)
