"""Pydantic-схемы для целевых проектов."""
from datetime import datetime

from pydantic import Field

from app.schemas.base import CoreScheme, OrmScheme


class CharityProjectCreate(CoreScheme):
    """Схема для создания целевого проекта."""

    name: str = Field(
        ...,
        min_length=5,
        max_length=100,
        description='Имя целевого проекта'
    )
    description: str = Field(
        ...,
        min_length=10,
        description='Описание целевого проекта'
    )
    full_amount: int = Field(
        ...,
        ge=1,
        description='Требуемая сумма'
    )


class CharityProjectUpdate(CoreScheme):
    """Схема для обновления целевого проекта."""

    name: str | None = Field(
        None,
        min_length=5,
        max_length=100,
        description='Имя целевого проекта'
    )
    description: str | None = Field(
        None,
        min_length=10,
        description='Описание целевого проекта'
    )
    full_amount: int | None = Field(
        None,
        ge=1,
        description='Требуемая сумма'
    )


class CharityProjectDB(OrmScheme):
    """Схема целевого проекта для ответа API."""

    id: int
    name: str
    description: str
    invested_amount: int
    full_amount: int
    fully_invested: bool
    create_date: datetime
    close_date: datetime | None = None
