"""Модель целевого благотворительного проекта."""
from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base, CommonMixin


class CharityProject(CommonMixin, Base):
    """Целевой проект фонда с суммой и сроками сбора средств."""

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        comment='Имя целевого проекта'
    )
    description: Mapped[str] = mapped_column(
        Text(),
        comment='Описание целевого проекта'
    )
    full_amount: Mapped[int] = mapped_column(
        Integer,
        comment='Требуемая сумма'
    )
    invested_amount: Mapped[int] = mapped_column(
        Integer,
        default=0,
        comment='Собранная на текущий момент сумма'
    )
    fully_invested: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        comment='Собрана ли нужная сумма для проекта'
    )
    create_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now,
        comment='Дата создания проекта'
    )
    close_date: Mapped[datetime | None] = mapped_column(
        DateTime,
        comment='Дата закрытия проекта'
    )
