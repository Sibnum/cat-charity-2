"""Модель пожертвования в фонд."""
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base, CommonMixin


class Donation(CommonMixin, Base):
    """Пожертвование с указанием суммы и статусом распределения."""

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey('user.id'),
        nullable=True,
    )

    comment: Mapped[str | None] = mapped_column(
        Text(),
        comment='Необязательное текстовое поле',
    )
    full_amount: Mapped[int] = mapped_column(
        Integer,
        comment='Сумма пожертвования'
    )
    invested_amount: Mapped[int] = mapped_column(
        Integer,
        default=0,
        comment='Cумма из пожертвования, которая распределена по проектам',
    )
    fully_invested: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        comment='Все ли деньги пожертвования переведены в проекты',
    )
    create_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now,
        comment='Дата пожертвования'
    )
    close_date: Mapped[datetime | None] = mapped_column(
        DateTime,
        comment='Дата распределения пожертвования по всем проектам'
    )
