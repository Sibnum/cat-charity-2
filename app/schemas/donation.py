"""Pydantic-схемы для пожертвований."""
from datetime import datetime

from pydantic import Field

from app.schemas.base import CoreScheme, OrmScheme


class DonationCreate(CoreScheme):
    """Схема для создания пожертвования."""

    comment: str | None = Field(
        None,
        description='Необязательное текстовое поле'
    )
    full_amount: int = Field(
        ...,
        ge=1,
        description='Сумма пожертвования'
    )


class DonationDB(OrmScheme):
    """Схема пожертвования для ответа после POST-запроса."""

    id: int
    full_amount: int
    comment: str | None = None
    create_date: datetime


class DonationFullInfoDB(OrmScheme):
    """Схема пожертвования для GET-запроса."""

    id: int
    user_id: int
    comment: str | None = None
    full_amount: int
    create_date: datetime
    invested_amount: int
    fully_invested: bool
    close_date: datetime | None = None
