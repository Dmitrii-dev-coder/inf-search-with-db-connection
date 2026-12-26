"""
Модуль для работы с БД PostgreSQL.

Содержит класс DBManager для подключения к базе данных,
создания таблиц и выполнения запросов.
Использует psycopg 3 для корректной работы с кодировками на Windows.
"""

import psycopg
from psycopg.rows import dict_row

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

    def connect(self) -> None:
        """
        Установить соединение с базой данных PostgreSQL.

        Создаёт соединение на основе параметров из конфигурации.
        psycopg 3 автоматически обрабатывает UTF8.
        """
        try:
            self.connection = psycopg.connect(
                host=self.config["host"],
                port=self.config["port"],
                dbname=self.config["dbname"],
                user=self.config["user"],
                password=self.config["password"],
            )
        except psycopg.OperationalError:
            # На Windows localhost может резолвиться в IPv6 (::1),
            # который не поддерживается. Пробуем 127.0.0.1.
            self.connection = psycopg.connect(
                host="127.0.0.1",
                port=self.config["port"],
                dbname=self.config["dbname"],
                user=self.config["user"],
                password=self.config["password"],
            )

    def close(self) -> None:
        """Закрыть соединение с базой данных."""
        if self.connection:
            self.connection.close()
            self.connection = None

    def insert_countries(self, countries_data: list) -> None:
        """
        Вставить данные о странах в таблицу countries.

        Args:
            countries_data (list): список словарей с данными о странах.
                Каждый словарь содержит: name, country_code, opensky_name,
                min_lat, min_lon, max_lat, max_lon.
        """
        if not self.connection:
            self.connect()

        with self.connection.cursor() as cursor:
            for country in countries_data:
                cursor.execute(
                    """
                    INSERT INTO countries (name, country_code, opensky_name, min_lat, min_lon, max_lat, max_lon)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT DO NOTHING
                """,
                    (
                        country["name"],
                        country["country_code"],
                        country["opensky_name"],
                        country["min_lat"],
                        country["min_lon"],
                        country["max_lat"],
                        country["max_lon"],
                    ),
                )
        self.connection.commit()
        print(f"Вставлено {len(countries_data)} записей о странах")

    def insert_aeroplanes(self, aeroplanes_data: list) -> None:
        """
        Вставить данные о самолётах в таблицу aeroplanes.

        Args:
            aeroplanes_data (list): список словарей с данными о самолётах.
                Каждый словарь содержит: icao24, callsign, country,
                longitude, latitude, velocity, altitude, last_contact.
        """
        if not self.connection:
            self.connect()

        with self.connection.cursor() as cursor:
            for plane in aeroplanes_data:
                cursor.execute(
                    """
                    INSERT INTO aeroplanes (icao24, callsign, country, longitude, latitude,
                                           velocity, altitude, last_contact)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT DO NOTHING
                """,
                    (
                        plane["icao24"],
                        plane["callsign"],
                        plane["country"],
                        plane["longitude"],
                        plane["latitude"],
                        plane["velocity"],
                        plane["altitude"],
                        plane["last_contact"],
                    ),
                )
        self.connection.commit()
        print(f"Вставлено {len(aeroplanes_data)} записей о самолётах")

    def get_countries_and_aeroplanes_count(self) -> list[dict]:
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

        with self.connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                SELECT
                    c.name,
                    c.country_code,
                    COUNT(a.id) AS aeroplanes_count
                FROM countries c
                LEFT JOIN aeroplanes a ON c.opensky_name = a.country
                GROUP BY c.id, c.name, c.country_code
                ORDER BY aeroplanes_count DESC
            """
            )
            return cursor.fetchall()

    def get_all_aeroplanes(self) -> list[dict]:
        """
        Получить список всех воздушных судов.

        Returns:
            list: список словарей с полной информацией о каждом самолёте.
                Каждый словарь содержит: id, icao24, callsign, country,
                longitude, latitude, velocity, altitude, last_contact.
        """
        if not self.connection:
            self.connect()

        with self.connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                SELECT id, icao24, callsign, country, longitude, latitude,
                       velocity, altitude, last_contact
                FROM aeroplanes
                ORDER BY velocity DESC
            """
            )
            return cursor.fetchall()

    def get_avg_speed(self) -> float:
        """
        Получить среднюю скорость по всем самолётам.

        Использует агрегатную функцию AVG для вычисления среднего значения.


        """
        if not self.connection:
            self.connect()

        with self.connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                SELECT AVG(velocity) AS avg_speed
                FROM aeroplanes
            """
            )
            result = cursor.fetchone()
            if result and result["avg_speed"] is not None:
                return float(result["avg_speed"])
            return 0.0

    def get_aeroplanes_with_higher_speed(self) -> tuple[list[dict], float]:
        """
        Получить список всех самолётов, у которых скорость выше средней.

        Сначала вычисляет среднюю скорость, затем фильтрует самолёты.

        Returns:
            tuple: (список самолётов, средняя скорость)
                Каждый словарь содержит: id, icao24, callsign, country,
                longitude, latitude, velocity, altitude, last_contact.
        """
        if not self.connection:
            self.connect()

        avg_speed = self.get_avg_speed()

        with self.connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                SELECT id, icao24, callsign, country, longitude, latitude,
                       velocity, altitude, last_contact
                FROM aeroplanes
                WHERE velocity > %s
                ORDER BY velocity DESC
            """,
                (avg_speed,),
            )
            return cursor.fetchall(), avg_speed

    def get_aeroplanes_with_keyword(self, keyword: str) -> list[dict]:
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

        with self.connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(
                """
                SELECT id, icao24, callsign, country, longitude, latitude,
                       velocity, altitude, last_contact
                FROM aeroplanes
                WHERE callsign ILIKE %s
                ORDER BY callsign
            """,
                (f"%{keyword}%",),
            )
            return cursor.fetchall()
