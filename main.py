"""
Точка входа приложения.

Содержит основную логику запуска:
- создание базы данных и таблиц
- получение данных из API
- заполнение таблиц
- запуск пользовательского интерфейса
"""

from src.db_manager import DBManager
from src.migration import create_tables, fill_tables
from src.user_interface import run_interface


def main():
    """
    Основная функция запуска приложения.

    Последовательно выполняет:
    1. Создание подключения к БД и таблиц
    2. Получение и заполнение данных
    3. Запуск пользовательского интерфейса
    """
    print("=" * 50)
    print("Информационная система: данные о самолётах")
    print("=" * 50)

    # Шаг 1: создание подключения к БД и таблиц
    print("\nПодключение к базе данных...")
    db_manager = DBManager()
    db_manager.connect()
    create_tables(db_manager)

    # Шаг 2: получение и заполнение данных
    fill_tables(db_manager)

    # Шаг 3: запуск пользовательского интерфейса
    print("\nЗапуск пользовательского интерфейса...\n")
    run_interface(db_manager)

    # Закрытие соединения
    db_manager.close()
    print("\nСоединение с БД закрыто")


if __name__ == "__main__":
    main()
