"""
Модуль миграций.

Содержит функции для создания таблиц в БД и заполнения их данными.
Отвечает за инициализацию схемы базы данных и загрузку данных из API.
"""

from src.db_manager import DBManager
from src.api import get_all_aeroplanes


def create_tables(db_manager):
    """
    Создать таблицы в базе данных.

    Создаёт таблицы countries и aeroplanes, если они ещё не существуют.

    Args:
        db_manager (DBManager): экземпляр менеджера БД с активным подключением.
    """
    db_manager.create_tables()


def fill_tables(db_manager):
    """
    Заполнить таблицы данными из API.

    Получает данные о странах и самолётах через API и вставляет
    их в соответствующие таблицы базы данных.

    Args:
        db_manager (DBManager): экземпляр менеджера БД с активным подключением.
    """
    print("\nПолучение данных из API...")
    countries_data, aeroplanes_data = get_all_aeroplanes()

    print("\nЗаполнение таблиц...")
    db_manager.insert_countries(countries_data)
    db_manager.insert_aeroplanes(aeroplanes_data)
    print("База данных заполнена")
