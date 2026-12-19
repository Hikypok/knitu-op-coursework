import pytest
import app_logic


def test_add_expense(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    inputs = iter(["100", "1", "Обед"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    app_logic.add_expense()
    expenses = app_logic._load_expenses()
    assert len(expenses) == 1
    assert expenses[0]["amount"] == 100
    assert expenses[0]["category"] == "Продукты"
    assert expenses[0]["comment"] == "Обед"


def test_cancel_expense(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("builtins.input", lambda _: "0")
    app_logic.add_expense()
    assert app_logic._load_expenses() == []


def test_invalid_expense_input(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    inputs = iter(["abc", "100", "99", "1", "Обед"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    app_logic.add_expense()
    expenses = app_logic._load_expenses()
    assert len(expenses) == 1
    assert expenses[0]["amount"] == 100


def test_set_and_remove_limit(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    inputs = iter(["1", "500"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    app_logic.set_limit()
    assert app_logic._load_limits()["Продукты"] == 500
    inputs = iter(["1", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    app_logic.set_limit()
    assert "Продукты" not in app_logic._load_limits()


def test_negative_limit(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    app_logic._save_limits({"Продукты": 500})
    inputs = iter(["1", "-100"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    app_logic.set_limit()
    assert app_logic._load_limits()["Продукты"] == 500


def test_limit_warning(monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(tmp_path)
    app_logic._save_limits({"Продукты": 100})
    app_logic._save_expenses([{"amount": 80, "category": "Продукты"}])
    inputs = iter(["50", "1", "Покупка"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    app_logic.add_expense()
    assert "Превышение лимита" in capsys.readouterr().out
    assert len(app_logic._load_expenses()) == 2


def test_add_category(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    inputs = iter(["1", "Книги", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    app_logic.edit_categories()
    assert "Книги" in app_logic._load_categories()


def test_rename_category(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    app_logic._save_categories(app_logic.DEFAULT_CATEGORIES.copy())
    app_logic._save_expenses([{"amount": 100, "category": "Продукты"}])
    app_logic._save_limits({"Продукты": 500})
    inputs = iter(["2", "1", "Еда", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    app_logic.edit_categories()
    assert "Еда" in app_logic._load_categories()
    assert app_logic._load_expenses()[0]["category"] == "Еда"
    assert app_logic._load_limits()["Еда"] == 500
    assert "Продукты" not in app_logic._load_limits()


def test_empty_statistics(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    app_logic.expense_stat()
    assert "Нет данных для анализа" in capsys.readouterr().out


def test_expense_statistics(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    app_logic._save_expenses(
        [
            {"amount": 100, "category": "Продукты"},
            {"amount": 200, "category": "Продукты"},
            {"amount": 300, "category": "Транспорт"},
        ]
    )
    app_logic.expense_stat()
    output = capsys.readouterr().out
    assert "300.00" in output
    assert "600.00" in output
    assert "ИТОГО" in output


def test_empty_history(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    app_logic.history()
    assert "История пуста" in capsys.readouterr().out


def test_expense_history(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    app_logic._save_expenses(
        [
            {
                "date": "2026-12-19 12:00",
                "amount": 100,
                "category": "Продукты",
                "comment": "Покупка",
            }
        ]
    )
    app_logic.history()
    output = capsys.readouterr().out
    assert "Продукты" in output
    assert "100.00" in output
    assert "Покупка" in output
