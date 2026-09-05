"""Эндпоинты для работы с пожертвованиями."""
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.core.user import current_superuser, current_user
from app.crud import donation_crud
from app.models.user import User
from app.schemas.donation import DonationCreate, DonationDB, DonationFullInfoDB

router = APIRouter()
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]
UserDep = Annotated[User, Depends(current_user)]
SuperUserDep = Annotated[User, Depends(current_superuser)]


@router.post(
    '/',
    response_model=DonationDB,
    response_model_exclude_none=True,
)
async def create_donation(
    donation_in: DonationCreate,
    session: SessionDep,
    user: UserDep,
):
    """Сделать пожертвование, только для зарегистрированных пользователей."""
    return await donation_crud.create(donation_in, session, user)


@router.get(
    '/my',
    response_model=list[DonationDB],
    response_model_exclude_none=True,
)
async def get_user_donations(
    session: SessionDep,
    user: UserDep,
):
    """Показать список пожертвований пользователя, выполняющего запрос.

    Только для зарегистрированных пользователей.
    """
    return await donation_crud.get_by_user(user.id, session)


@router.get(
    '/',
    response_model=list[DonationFullInfoDB],
    response_model_exclude_none=True,
)
async def get_all_donations(
    session: SessionDep,
    user: SuperUserDep,
):
    """Показать список всех пожертвований, только для суперюзеров."""
    return await donation_crud.get_multi(session)
