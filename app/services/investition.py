"""Сервис распределения пожертвований по открытым проектам."""
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.charity_project import CharityProject
from app.models.donation import Donation


async def invest(
        source: Donation | CharityProject,
        session: AsyncSession,
) -> None:
    """Распределяет свободные пожертвования по открытым проектам."""
    open_projects = await session.execute(
        select(CharityProject)
        .where(CharityProject.fully_invested.is_(False))
        .order_by(CharityProject.create_date, CharityProject.id)
    )
    open_donations = await session.execute(
        select(Donation)
        .where(Donation.fully_invested.is_(False))
        .order_by(Donation.create_date, Donation.id)
    )
    projects = list(open_projects.scalars().all())
    donations = list(open_donations.scalars().all())

    if isinstance(source, CharityProject) and source not in projects:
        projects.append(source)
    elif isinstance(source, Donation) and source not in donations:
        donations.append(source)

    for donation in donations:
        for project in projects:
            donation_invested = donation.invested_amount or 0
            project_invested = project.invested_amount or 0
            remaining = donation.full_amount - donation_invested
            if remaining <= 0:
                break
            needed = project.full_amount - project_invested
            if needed <= 0:
                continue

            to_transfer = min(remaining, needed)

            donation.invested_amount = donation_invested + to_transfer
            project.invested_amount = project_invested + to_transfer

            if donation.invested_amount == donation.full_amount:
                donation.fully_invested = True
                donation.close_date = datetime.now()

            if project.invested_amount == project.full_amount:
                project.fully_invested = True
                project.close_date = datetime.now()

    session.add_all([*donations, *projects])
    await session.commit()
