"""Конфигурация приложения, загружаемая из переменных окружения."""
from typing import Optional

from pydantic import EmailStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки приложения, читаемые из файла .env."""

    app_title: str = 'Фонд QRКот'
    description: str = (
        'Благотворительный фонд поддержки котиков '
        'через добровольные пожертвования'
    )
    database_url: str = 'sqlite+aiosqlite:///./fastapi.db'
    secret: str = 'secret'
    first_superuser_email: Optional[EmailStr] = None
    first_superuser_password: Optional[str] = None

    model_config = SettingsConfigDict(env_file='.env')


settings = Settings()
