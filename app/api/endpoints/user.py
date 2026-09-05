"""Роутеры аутентификации и управления пользователями."""
from fastapi import APIRouter

from app.core.user import auth_backend, fastapi_users
from app.schemas.user import UserCreate, UserRead, UserUpdate

# Создаём новый роутер:
router = APIRouter()

# Подключаем роутер аутентификации (логин/логаут по JWT).
router.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix='/auth/jwt',
    tags=['auth'],
)

# Создаём роутер для регистрации пользователей.
router.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix='/auth',
    tags=['auth'],
)

# Создаём роутер для управления пользователями.
users_router = fastapi_users.get_users_router(UserRead, UserUpdate)
# Отключаем эндпоинт для удаления пользователя: у каждого эндпоинта
# в библиотеке FastAPI Users есть "личное имя", устанавливаемое в параметре
# name эндпоинта. Имя эндпоинта для удаления пользователей —
# 'users:delete_user'. Заново переподключаем к роутеру все эндпоинты,
# исключив эндпоинт для удаления пользователя.
users_router.routes = [
    route for route in users_router.routes if route.name != 'users:delete_user'
]
# Подключаем изменённый роутер по старому адресу.
router.include_router(
    users_router,
    prefix='/users',
    tags=['users'],
)