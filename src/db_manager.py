"""
Модуль для работы с БД PostgreSQL.

Содержит класс DBManager для подключения к базе данных,
создания таблиц и выполнения запросов.
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from src.config import DB_CONFIG


class DBManager:
    """
    Менеджер для работы с базой данных PostgreSQL.

    Обеспечивает подключение к БД, создание таблиц и выполнение
    запросов для работы с данными о странах и самолётах.
    """

    def __init__(self, config=None):
        """
        Инициализация подключения к БД.

        Args:
            config (dict, optional): параметры подключения.
                Если не указан, используется конфигурация по умолчанию из config.py.
        """
        self.config = config or DB_CONFIG
        self.connection = None

    def connect(self):
        """
        Установить соединение с базой данных PostgreSQL.

        Создаёт соединение на основе параметров из конфигурации.
        """
        self.connection = psycopg2.connect(
            host=self.config["host"],
            port=self.config["port"],
            dbname=self.config["dbname"],
            user=self.config["user"],
            password=self.config["password"],
        )

    def close(self):
        """Закрыть соединение с базой данных."""
        if self.connection:
            self.connection.close()
            self.connection = None

    def get_countries_and_aeroplanes_count(self):
        """
        Получить список всех стран и количество самолётов в их воздушных пространствах.

        Использует JOIN таблиц countries и aeroplanes для объединения данных.

        Returns:
            list: список словарей, каждый содержит:
                - name (str): название страны
                - country_code (str): код страны
                - aeroplanes_count (int): количество самолётов
        """
        if not self.connection:
            self.connect()

        cursor = self.connection.cursor(cursor_factory=RealDictCursor)
        cursor.execute("""
            SELECT
                c.name,
                c.country_code,
                COUNT(a.id) AS aeroplanes_count
            FROM countries c
            LEFT JOIN aeroplanes a ON c.country_code = a.country
            GROUP BY c.id, c.name, c.country_code
            ORDER BY aeroplanes_count DESC
        """)

        results = cursor.fetchall()
        cursor.close()
        return [dict(row) for row in results]

    def get_all_aeroplanes(self):
        """
        Получить список всех воздушных судов.

        Returns:
            list: список словарей с полной информацией о каждом самолёте.
                Каждый словарь содержит: id, icao24, callsign, country,
                longitude, latitude, velocity, altitude, last_contact.
        """
        if not self.connection:
            self.connect()

        cursor = self.connection.cursor(cursor_factory=RealDictCursor)
        cursor.execute("""
            SELECT id, icao24, callsign, country, longitude, latitude,
                   velocity, altitude, last_contact
            FROM aeroplanes
            ORDER BY velocity DESC
        """)

        results = cursor.fetchall()
        cursor.close()
        return [dict(row) for row in results]

    def get_avg_speed(self):
        """
        Получить среднюю скорость по всем самолётам.

        Использует агрегатную функцию AVG для вычисления среднего значения.

        Returns:
            float: средняя скорость самолётов.
                Возвращает 0.0, если самолёты отсутствуют.
        """
        if not self.connection:
            self.connect()

        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT AVG(velocity) AS avg_speed
            FROM aeroplanes
        """)

        result = cursor.fetchone()
        cursor.close()

        if result and result[0] is not None:
            return float(result[0])
        return 0.0

    def get_aeroplanes_with_higher_speed(self):
        """
        Получить список всех самолётов, у которых скорость выше средней.

        Сначала вычисляе�� среднюю скорость, затем фильтрует самолёты.

        Returns:
            list: список словарей с данными о самолётах со скоростью выше средней.
                Каждый словарь содержит: id, icao24, callsign, country,
                longitude, latitude, velocity, altitude, last_contact.
        """
        if not self.connection:
            self.connect()

        avg_speed = self.get_avg_speed()

        cursor = self.connection.cursor(cursor_factory=RealDictCursor)
        cursor.execute("""
            SELECT id, icao24, callsign, country, longitude, latitude,
                   velocity, altitude, last_contact
            FROM aeroplanes
            WHERE velocity > %s
            ORDER BY velocity DESC
        """, (avg_speed,))

        results = cursor.fetchall()
        cursor.close()
        return [dict(row) for row in results], avg_speed

    def get_aeroplanes_with_keyword(self, keyword):
        """
        Получить список всех самолётов, в позывном которых содержатся переданные символы.

        Использует ILIKE для поиска без учёта регистра.

        Args:
            keyword (str): символы для поиска в позывном (callsign).
                Пример: 'ACA' — самолёты авиакомпании Air Canada.

        Returns:
            list: список словарей с данными о найденных самолётах.
                Каждый словарь содержит: id, icao24, callsign, country,
                longitude, latitude, velocity, altitude, last_contact.
        """
        if not self.connection:
            self.connect()

        cursor = self.connection.cursor(cursor_factory=RealDictCursor)
        cursor.execute("""
            SELECT id, icao24, callsign, country, longitude, latitude,
                   velocity, altitude, last_contact
            FROM aeroplanes
            WHERE callsign ILIKE %s
            ORDER BY callsign
        """, (f"%{keyword}%",))

        results = cursor.fetchall()
        cursor.close()
        return [dict(row) for row in results]
