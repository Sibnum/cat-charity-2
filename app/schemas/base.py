"""Базовые классы Pydantic-схем."""
from pydantic import BaseModel, ConfigDict


class CoreScheme(BaseModel):
    """Базовый класс схем, запрещающий передачу лишних полей."""

    model_config = ConfigDict(extra='forbid')


class OrmScheme(CoreScheme):
    """Базовый класс схем, читающих данные из ORM-объектов."""

    model_config = ConfigDict(from_attributes=True, extra='forbid')
