"""Эндпоинты для работы с пожертвованиями."""
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.crud import donation_crud
from app.schemas.donation import DonationCreate, DonationDB, DonationFullInfoDB

router = APIRouter()
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]


@router.post(
    '/',
    response_model=DonationDB,
    response_model_exclude_none=True,
)
async def create_donation(
    donation_in: DonationCreate,
    session: SessionDep,
):
    """Создаёт новое пожертвование."""
    return await donation_crud.create(donation_in, session)


@router.get(
    '/',
    response_model=list[DonationFullInfoDB],
    response_model_exclude_none=True,
)
async def get_all_donations(session: SessionDep):
    """Возвращает список всех пожертвований."""
    return await donation_crud.get_multi(session)