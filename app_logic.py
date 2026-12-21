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
    try:
        with open(CATEGORIES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        _save_categories(DEFAULT_CATEGORIES)
        return DEFAULT_CATEGORIES.copy()


def _save_categories(categories: list[str]) -> None:
    """Сохраняет список категорий в JSON-файл."""
    with open(CATEGORIES_FILE, "w", encoding="utf-8") as f:
        json.dump(categories, f, ensure_ascii=False, indent=2)


def _load_expenses() -> list[dict]:
    """Загружает расходы из JSON-файла."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def _save_expenses(data: list[dict]) -> None:
    """Сохраняет список расходов в JSON-файл."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _load_limits() -> dict[str, float]:
    """Загружает лимиты из файла или возвращает пустой словарь."""
    try:
        with open(LIMITS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _save_limits(limits: dict[str, float]) -> None:
    """Сохраняет лимиты в JSON-файл."""
    with open(LIMITS_FILE, "w", encoding="utf-8") as f:
        json.dump(limits, f, ensure_ascii=False, indent=2)


# Основные функции приложения


def add_expense() -> None:
    """Добавляет новый расход с проверкой лимита и сохранением в файл."""
    categories = _load_categories()
    print("-" * 70)
    print("ДОБАВЛЕНИЕ РАСХОДА")
    print("-" * 70)
    amount = cat = comment = None
    while True:
        try:
            if amount is None:
                val = float(input("Сумма расхода: "))
                if val == 0:
                    print("Операция отменена.")
                    return
                elif val <= 0:
                    raise ValueError("Сумма должна быть положительной!")
                amount = val
            print("\nКАТЕГОРИИ:")
            for i, c in enumerate(categories, start=1):
                print(f"{i}. {c}")
            print("-" * 70)
            if cat is None:
                idx = int(input(f"Номер категории (1-{len(categories)}): "))
                if idx == 0:
                    print("Операция отменена.")
                    return
                elif not 1 <= idx <= len(categories):
                    raise IndexError()
                cat = categories[idx - 1]
            if comment is None:
                comment = input("Комментарий (Enter - пропустить): ").strip()
                break
        except (ValueError, IndexError):
            print("Ошибка ввода данных. Попробуйте снова.")
    # Проверка лимита перед сохранением
    limits = _load_limits()
    if cat in limits:
        expenses = _load_expenses()
        current_total = sum(x["amount"] for x in expenses if x["category"] == cat)
        if current_total + amount > limits[cat]:
            print("\nВНИМАНИЕ! Превышение лимита:")
            print(f"  Категория: {cat}")
            print(f"  Лимит: {limits[cat]:.2f} руб.")
            print(f"  Уже потрачено: {current_total:.2f} руб.")
            print(f"  После добавления: {current_total + amount:.2f} руб.")
            print(
                f"  Превышение на: {(current_total + amount - limits[cat]):.2f} руб.\n"
            )
    expense = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "amount": amount,
        "category": cat,
        "comment": comment,
    }
    data = _load_expenses()
    data.append(expense)
    _save_expenses(data)
    print(f"\nРасход {amount} руб. ({cat}) успешно добавлен.")


def expense_stat() -> None:
    """Показывает статистику расходов по категориям."""
    data = _load_expenses()
    if not data:
        print("Нет данных для анализа.")
        return
    stats = {}
    total = 0
    for x in data:
        cat = x.get("category", "Без категории")
        amt = x.get("amount", 0)
        stats[cat] = stats.get(cat, 0) + amt
        total += amt
    print("-" * 70)
    print("СТАТИСТИКА РАСХОДОВ")
    print("-" * 70)
    for k, v in sorted(stats.items(), key=lambda x: x[1], reverse=True):
        print(f"  {k:25} {v:>10.2f} руб.")
    print("-" * 70)
    print(f"  {'ИТОГО':25} {total:>10.2f} руб.")
    print()


def history() -> None:
    """Выводит полную историю расходов."""
    data = _load_expenses()
    if not data:
        print("История пуста.")
        return
    print("-" * 70)
    print("ИСТОРИЯ РАСХОДОВ")
    print("-" * 70)
    for i, x in enumerate(data, 1):
        print(f"{i}. {x['date']} | {x['category']:15} | {x['amount']:>8.2f} руб.")
        if x.get("comment"):
            print(f"   Комментарий: {x['comment']}")
    print("-" * 70)
    print(f"Всего записей: {len(data)}\n")


def set_limit() -> None:
    """Установка или изменение лимита для категории."""
    categories = _load_categories()
    limits = _load_limits()
    print("\n" + "-" * 70)
    print("УСТАНОВКА ЛИМИТОВ")
    print("-" * 70)
    for i, c in enumerate(categories, start=1):
        current = limits.get(c, 0)
        status = f"{current:.2f} руб." if current else "не установлен"
        print(f"  {i}. {c:20} [{status}]")
    print("-" * 70)
    print("  0. Выход в главное меню\n")
    try:
        idx = int(input("Выберите категорию (номер): "))
        if idx == 0:
            return
        if not 1 <= idx <= len(categories):
            raise IndexError()
        category = categories[idx - 1]
        amount = float(input(f"Введите лимит для '{category}' (0 - снять лимит): "))
        if amount < 0:
            print("Ошибка: Лимит не может быть отрицательным!")
            return
        elif amount == 0:
            if category in limits:
                del limits[category]
                print(f"Лимит для '{category}' снят.")
        else:
            limits[category] = amount
            print(f"Лимит для '{category}' установлен: {amount:.2f} руб.")
        _save_limits(limits)
    except ValueError:
        print("Ошибка: введите корректное число!")
    except IndexError:
        print(f"Ошибка: введите число от 0 до {len(categories)}!")


def edit_categories() -> None:
    """Редактирование списка категорий с сохранением в файл."""
    while True:
        categories = _load_categories()
        print("\n" + "-" * 70)
        print("УПРАВЛЕНИЕ КАТЕГОРИЯМИ")
        print("-" * 70)
        for i, c in enumerate(categories, start=1):
            print(f"  {i}. {c}")
        print("-" * 70)
        print("  1. Добавить новую категорию")
        print("  2. Изменить название категории")
        print("  0. Выход в главное меню\n")
        try:
            choice = input("Выберите действие: ").strip()
            if choice == "0":
                return
            elif choice == "1":
                new_cat = input("Введите название новой категории: ").strip().title()
                if not new_cat:
                    print("Ошибка: категория не может быть пустой!")
                elif new_cat in categories:
                    print(f"Ошибка: категория '{new_cat}' уже существует!")
                else:
                    categories.append(new_cat)
                    _save_categories(categories)
                    print(f"Категория '{new_cat}' успешно добавлена.")
            elif choice == "2":
                idx = int(
                    input(
                        f"Введите номер категории для изменения (1-{len(categories)}): "
                    )
                )
                if not 1 <= idx <= len(categories):
                    raise IndexError()
                new_name = input("Введите новое название: ").strip().title()
                if not new_name:
                    print("Ошибка: название не может быть пустым!")
                elif new_name in categories:
                    print(f"Ошибка: категория '{new_name}' уже существует!")
                else:
                    old_name = categories[idx - 1]
                    categories[idx - 1] = new_name
                    # Обновляем категорию в сохранённых расходах
                    expenses = _load_expenses()
                    for expense in expenses:
                        if expense.get("category") == old_name:
                            expense["category"] = new_name
                    # Переносим лимит на новое название категории
                    limits = _load_limits()
                    if old_name in limits:
                        limits[new_name] = limits.pop(old_name)
                    # Сохраняем все изменения
                    _save_categories(categories)
                    _save_expenses(expenses)
                    _save_limits(limits)

                    print(f"Категория '{old_name}' изменена на '{new_name}'.")
                    print("Связанные расходы и лимиты также обновлены.")
            else:
                print("Неверный выбор. Попробуйте снова.")
        except ValueError:
            print("Ошибка: введите корректный номер!")
        except IndexError:
            print(f"Ошибка: введите число от 1 до {len(categories)}!")
