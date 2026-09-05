"""Эндпоинты для работы с целевыми проектами."""
from http import HTTPStatus
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.core.user import current_superuser
from app.crud import charity_project_crud
from app.models.user import User
from app.schemas.charity_project import (CharityProjectCreate,
                                         CharityProjectDB,
                                         CharityProjectUpdate)

router = APIRouter()
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]
SuperUserDep = Annotated[User, Depends(current_superuser)]


@router.post(
    '/',
    response_model=CharityProjectDB,
    response_model_exclude_none=True,
)
async def create_new_project(
    project_in: CharityProjectCreate,
    session: SessionDep,
    user: SuperUserDep,
):
    """Создаёт новый целевой проект."""
    try:
        return await charity_project_crud.create(project_in, session)
    except ValueError as error:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=str(error)
        ) from error


@router.get(
    '/',
    response_model=list[CharityProjectDB],
    response_model_exclude_none=True,
)
async def get_all_projects(session: SessionDep):
    """Возвращает список всех целевых проектов."""
    return await charity_project_crud.get_multi(session)


@router.get(
    '/{project_id}',
    response_model=CharityProjectDB,
    response_model_exclude_none=True,
)
async def get_project(project_id: int, session: SessionDep):
    """Возвращает целевой проект по идентификатору."""
    project = await charity_project_crud.get(project_id, session)
    if project is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail='Целевой проект не найден.'
        )
    return project


@router.patch(
    '/{project_id}',
    response_model=CharityProjectDB,
    response_model_exclude_none=True,
)
async def update_project(
    project_id: int,
    obj_in: CharityProjectUpdate,
    session: SessionDep,
    user: SuperUserDep,
):
    """Обновляет целевой проект по идентификатору."""
    project = await charity_project_crud.get(project_id, session)
    if project is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail='Целевой проект не найден.'
        )
    try:
        return await charity_project_crud.update(project, obj_in, session)
    except ValueError as error:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=str(error)
        ) from error


@router.delete(
    '/{project_id}',
    response_model=CharityProjectDB,
    response_model_exclude_none=True,
)
async def delete_project(
    project_id: int,
    session: SessionDep,
    user: SuperUserDep,
):
    """Удаляет целевой проект по идентификатору."""
    project = await charity_project_crud.get(project_id, session)
    if project is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail='Целевой проект не найден.'
        )
    try:
        return await charity_project_crud.remove(project, session)
    except ValueError as error:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=str(error)
        ) from error
