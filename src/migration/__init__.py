"""
Модуль миграций.

Содержит функции для создания таблиц в БД на основе SQL-файлов
и заполнения их данными.
"""

import os
from src.db_manager import DBManager
from src.api import get_all_aeroplanes


def create_tables(db_manager):
    """
    Создать таблицы в базе данных на основе SQL-файлов.

    Читает и выполняет SQL-файлы из папки migration для создания
    таблиц countries и aeroplanes.

    Args:
        db_manager (DBManager): экземпляр менеджера БД с активным подключением.
    """
    if not db_manager.connection:
        db_manager.connect()

    # Путь к папке с SQL-файлами
    migration_dir = os.path.join(os.path.dirname(__file__))

    # Сортируем файлы для правильного порядка выполнения
    sql_files = sorted([
        f for f in os.listdir(migration_dir)
        if f.endswith(".sql")
    ])

    for sql_file in sql_files:
        sql_path = os.path.join(migration_dir, sql_file)
        with open(sql_path, "r", encoding="utf-8") as file:
            sql_query = file.read()

        cursor = db_manager.connection.cursor()
        cursor.execute(sql_query)
        db_manager.connection.commit()
        cursor.close()
        print(f"Выполнен SQL-файл: {sql_file}")


def fill_tables(db_manager):
    """
    Заполнить таблицы данными из API.

    Получает данные о странах и самолётах через API и вставляет
    их в соответствующие таблицы базы данных.
    Перед заполнением очищает таблицы от старых данных.

    Args:
        db_manager (DBManager): экземпляр менеджера БД с активным подключением.
    """
    print("\nПолучение данных из API...")
    countries_data, aeroplanes_data = get_all_aeroplanes()

    print("\nЗаполнение таблиц...")
    # Очистка таблиц перед заполнением
    cursor = db_manager.connection.cursor()
    cursor.execute("DELETE FROM aeroplanes")
    cursor.execute("DELETE FROM countries")
    db_manager.connection.commit()
    cursor.close()

    db_manager.insert_countries(countries_data)
    db_manager.insert_aeroplanes(aeroplanes_data)
    print("База данных заполнена")
