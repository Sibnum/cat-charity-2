"""Инициализация базы данных, движка и асинхронных сессий."""
from sqlalchemy import Integer
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import (DeclarativeBase, Mapped, declared_attr,
                            mapped_column)

from app.core.config import settings


class Base(DeclarativeBase):
    """Базовый декларативный класс для всех моделей базы данных."""


class CommonMixin:
    """Миксин с общим идентификатором и именем таблицы для моделей."""

    @declared_attr
    def __tablename__(cls):
        """Возвращает имя таблицы из имени класса в нижнем регистре."""
        return cls.__name__.lower()

    id: Mapped[int] = mapped_column(Integer, primary_key=True)


engine = create_async_engine(settings.database_url)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def get_async_session():
    """Генератор асинхронной сессии для использования в зависимостях."""
    async with AsyncSessionLocal() as async_session:
        yield async_session
