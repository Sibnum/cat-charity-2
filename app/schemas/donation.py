"""Pydantic-схемы для пожертвований."""
from datetime import datetime

from pydantic import Field

from app.schemas.base import OrmScheme


class DonationBase(OrmScheme):
    """Общие поля пожертвования."""

    full_amount: int = Field(
        ...,
        ge=1,
        description='Сумма пожертвования'
    )
    comment: str | None = Field(
        None,
        description='Необязательное текстовое поле'
    )


class DonationCreate(DonationBase):
    """Схема для создания пожертвования."""


class DonationDB(DonationBase):
    """Схема пожертвования для ответа после POST-запроса."""

    id: int
    create_date: datetime


class DonationFullInfoDB(DonationBase):
    """Схема пожертвования для GET-запроса."""

    id: int
    user_id: int
    create_date: datetime
    invested_amount: int
    fully_invested: bool
    close_date: datetime | None = None
