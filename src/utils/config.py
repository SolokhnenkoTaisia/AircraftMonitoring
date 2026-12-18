"""Модуль для загрузки настроек проекта."""

import os

from dotenv import load_dotenv

load_dotenv()


def get_database_config() -> dict:
    """Возвращает настройки подключения к PostgreSQL."""
    required_settings = [
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
        "DB_HOST",
        "DB_PORT",
    ]

    missing = [setting for setting in required_settings if not os.getenv(setting)]

    if missing:
        raise ValueError(f"Отсутствуют настройки в .env: {', '.join(missing)}")

    return {
        "dbname": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "host": os.getenv("DB_HOST"),
        "port": int(os.environ["DB_PORT"]),
    }
