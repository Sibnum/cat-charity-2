"""CRUD-операции для пожертвований."""
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.donation import Donation
from app.schemas.donation import DonationCreate
from app.services.investition import invest


class DonationCRUD(CRUDBase):
    """Класс описывающий методы CRUD для пожертвований."""

    async def create(
            self,
            obj_in: DonationCreate,
            session: AsyncSession,
    ):
        """Создаёт пожертвование и запускает процесс инвестирования."""
        obj_in_data = obj_in.model_dump()
        db_obj: Donation = Donation(**obj_in_data)
        session.add(db_obj)
        await invest(db_obj, session)
        await session.refresh(db_obj)
        return db_obj
