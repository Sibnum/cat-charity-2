"""Пакет CRUD-модулей и их готовые экземпляры для моделей."""
from app.crud.charity_project import CharityProjectCRUD
from app.crud.donation import DonationCRUD
from app.models.charity_project import CharityProject
from app.models.donation import Donation

charity_project_crud = CharityProjectCRUD(CharityProject)
donation_crud = DonationCRUD(Donation)

__all__ = (
    'charity_project_crud',
    'donation_crud',
)