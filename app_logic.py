"""Модуль основных функций приложения для учета личных расходов."""

import json
from datetime import datetime

# Константы путей к файлам данных
DATA_FILE = "data.json"
CATEGORIES_FILE = "categories.json"
LIMITS_FILE = "limits.json"

# Базовые категории по умолчанию (используются при первом запуске)
DEFAULT_CATEGORIES = [
    "Продукты",
    "Транспорт",
    "Развлечения",
    "Здоровье",
    "Одежда",
    "Коммунальные услуги",
    "Другое",
]


# Вспомогательные функции работы с файлами


def _load_categories() -> list[str]:
    """Загружает список категорий из файла или возвращает базовый набор."""
    print("в разработке")


def _save_categories(categories: list[str]) -> None:
    """Сохраняет список категорий в JSON-файл."""
    print("в разработке")


def _load_expenses() -> list[dict]:
    """Загружает расходы из JSON-файла."""
    print("в разработке")


def _save_expenses(data: list[dict]) -> None:
    """Сохраняет список расходов в JSON-файл."""
    print("в разработке")


def _load_limits() -> dict[str, float]:
    """Загружает лимиты из файла или возвращает пустой словарь."""
    print("в разработке")


def _save_limits(limits: dict[str, float]) -> None:
    """Сохраняет лимиты в JSON-файл."""
    print("в разработке")


# Основные функции приложения


def add_expense() -> None:
    """Добавляет новый расход с проверкой лимита и сохранением в файл."""
    categories = _load_categories()
    print("-" * 70)
    print("ДОБАВЛЕНИЕ РАСХОДА")
    print("-" * 70)
    for i, c in enumerate(categories, start=1):
        print(f"{i}. {c}")
    print("-" * 70)
    print("в разработке")


def expense_stat() -> None:
    """Показывает статистику расходов по категориям."""
    print("в разработке")


def history() -> None:
    """Выводит полную историю расходов."""
    print("в разработке")


def set_limit() -> None:
    """Установка или изменение лимита для категории."""
    print("в разработке")


def edit_categories() -> None:
    """Редактирование списка категорий с сохранением в файл."""
    print("в разработке")
