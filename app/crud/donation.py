"""CRUD-операции для пожертвований."""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.donation import Donation
from app.models.user import User
from app.schemas.donation import DonationCreate
from app.services.investition import invest


class DonationCRUD(CRUDBase):
    """Класс описывающий методы CRUD для пожертвований."""

    async def create(
            self,
            obj_in: DonationCreate,
            session: AsyncSession,
            user: User,
    ):
        """Создаёт пожертвование от имени пользователя.

        Запускает процесс инвестирования и возвращает созданный объект.
        """
        obj_in_data = obj_in.model_dump()
        db_obj: Donation = Donation(**obj_in_data, user_id=user.id)
        session.add(db_obj)
        await invest(db_obj, session)
        await session.refresh(db_obj)
        return db_obj

    async def get_by_user(
            self,
            user_id: int,
            session: AsyncSession,
    ):
        """Возвращает список пожертвований указанного пользователя."""
        donations = await session.execute(
            select(Donation).where(Donation.user_id == user_id)
        )
        return donations.scalars().all()
