"""
Тесты для модуля utils.

Проверка вспомогательных функций для форматирования вывода.
"""

from src.utils import (create_aeroplanes_table, create_speed_table,
                       format_callsign)

# Проверка функций format_callsign из модуля src.utils
# 0 Проверка функции format_callsign


def test_001_format_callsign_with_valid_callsign() -> None:
    """Тест 001 Проверяет, что валидный позывной возвращается без изменений"""
    result = format_callsign("BAW142")
    assert result == "BAW142"


def test_002_format_callsign_with_empty_string() -> None:
    """Тест 002 Проверяет, что пустой позывной заменяется на прочерк"""
    result = format_callsign("")
    assert result == "[dim]-[/dim]"


def test_003_format_callsign_with_none() -> None:
    """Тест 003 Проверяет, что None обрабатывается как пустая строка"""
    result = format_callsign(None)
    assert result == "[dim]-[/dim]"


# Проверка функции create_aeroplanes_table


def test_004_create_aeroplanes_table_returns_table() -> None:
    """Тест 004 Проверяет, что функция возвращает объект Table"""
    result = create_aeroplanes_table("Тестовая таблица")
    assert result is not None
    assert result.title == "Тестовая таблица"


def test_005_create_aeroplanes_table_has_columns() -> None:
    """Тест 005 Проверяет, что таблица имеет нужное количество колонок"""
    result = create_aeroplanes_table("Тест")
    assert len(result.columns) == 7


# Проверка функции create_speed_table


def test_006_create_speed_table_returns_table() -> None:
    """Тест 006 Проверяет, что функция возвращает объект Table"""
    result = create_speed_table("Тестовая таблица скорости")
    assert result is not None
    assert result.title == "Тестовая таблица скорости"


def test_007_create_speed_table_has_correct_columns() -> None:
    """Тест 007 Проверяет, что таблица скорости имеет 5 колонок"""
    result = create_speed_table("Тест")
    assert len(result.columns) == 5


def test_008_create_aeroplanes_table_vs_speed_table_columns() -> None:
    """Тест 008 Проверяет, что таблица самолётов имеет больше колонок, чем таблица скорости"""
    aero_table = create_aeroplanes_table("Авиация")
    speed_table = create_speed_table("Скорость")
    assert len(aero_table.columns) > len(speed_table.columns)
