"""
Тесты для модуля migration.

Проверка существования SQL-файлов и функций миграции.
"""

import os
from unittest.mock import patch, MagicMock, PropertyMock
from src.migration import create_tables, fill_tables
from src.db_manager import DBManager


# Проверка функций create_tables, fill_tables из модуля src.migration
# 0 Проверка функции create_tables
# 1 Проверка функции fill_tables


def test_001_create_table_countries_sql_exists():
    """Тест 001 Проверяет, что SQL-файл для таблицы countries существует"""
    migration_dir = os.path.join(os.path.dirname(__file__), "..", "src", "migration")
    sql_path = os.path.join(migration_dir, "create_table_countries.sql")
    assert os.path.exists(sql_path), "Файл create_table_countries.sql не найден"


def test_002_create_table_aeroplanes_sql_exists():
    """Тест 002 Проверяет, что SQL-файл для таблицы aeroplanes существует"""
    migration_dir = os.path.join(os.path.dirname(__file__), "..", "src", "migration")
    sql_path = os.path.join(migration_dir, "create_table_aeroplanes.sql")
    assert os.path.exists(sql_path), "Файл create_table_aeroplanes.sql не найден"


def test_003_create_table_countries_sql_not_empty():
    """Тест 003 Проверяет, что SQL-файл для таблицы countries не пустой"""
    migration_dir = os.path.join(os.path.dirname(__file__), "..", "src", "migration")
    sql_path = os.path.join(migration_dir, "create_table_countries.sql")
    with open(sql_path, "r", encoding="utf-8") as file:
        content = file.read().strip()
        assert len(content) > 0, "Файл create_table_countries.sql пустой"
        assert "CREATE TABLE" in content.upper(), "В файле нет CREATE TABLE"


def test_004_create_table_aeroplanes_sql_not_empty():
    """Тест 004 Проверяет, что SQL-файл для таблицы aeroplanes не пустой"""
    migration_dir = os.path.join(os.path.dirname(__file__), "..", "src", "migration")
    sql_path = os.path.join(migration_dir, "create_table_aeroplanes.sql")
    with open(sql_path, "r", encoding="utf-8") as file:
        content = file.read().strip()
        assert len(content) > 0, "Файл create_table_aeroplanes.sql пустой"
        assert "CREATE TABLE" in content.upper(), "В файле нет CREATE TABLE"


def test_005_create_tables_function_exists():
    """Тест 005 Проверяет, что функция create_tables существует"""
    assert callable(create_tables), "create_tables не является вызываемой функцией"


def test_006_fill_tables_function_exists():
    """Тест 006 Проверяет, что функция fill_tables существует"""
    assert callable(fill_tables), "fill_tables не является вызываемой функцией"


def test_007_create_tables_function_signature():
    """Тест 007 Проверяет, что create_tables принимает один аргумент"""
    import inspect
    sig = inspect.signature(create_tables)
    params = list(sig.parameters.keys())
    assert "db_manager" in params, "create_tables должен принимать db_manager"


def test_008_fill_tables_function_signature():
    """Тест 008 Проверяет, что fill_tables принимает один аргумент"""
    import inspect
    sig = inspect.signature(fill_tables)
    params = list(sig.parameters.keys())
    assert "db_manager" in params, "fill_tables должен принимать db_manager"
