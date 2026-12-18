from app_logic import add_expense, expense_stat, set_limit, edit_categories, history


def main():
    """Основной цикл программы с главным меню"""
    while True:
        print("=" * 70)
        print("ТРЕКЕР ЛИЧНЫХ РАСХОДОВ")
        print("=" * 70)
        print(
            "1. Добавить расход\n"
            "2. Статистика расходов\n"
            "3. Установить лимиты\n"
            "4. Редактирование категорий\n"
            "5. История расходов\n"
            "0. Выход из программы"
        )
        choice = input("\nВыберите раздел: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            expense_stat()
        elif choice == "3":
            set_limit()
        elif choice == "4":
            edit_categories()
        elif choice == "5":
            history()
        elif choice == "0":
            print("До свидания! Работа завершена")
            break
        else:
            print("Неверный выбор. Попробуйте снова\n")


if __name__ == "__main__":
    main()
