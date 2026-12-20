"""
Модуль конфигурации приложения.

Содержит параметры подключения к БД, URL-ы API и список выбранных стран.
"""

from dotenv import load_dotenv
import os

# Загрузка переменных окружения из файла .env
load_dotenv()

# Параметры подключения к БД PostgreSQL
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "aircraft_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "postgres"),
}

# URL-ы API
API_CONFIG = {
    "opensky_base_url": "https://opensky-network.org/api/rest/v1",
    "nominatim_url": "https://nominatim.openstreetmap.org/search",
}

# Список выбранных стран для отслеживания (не менее 4, минимум 10)
# Формат: (название_на_английском, код_страны, название_на_русском)
COUNTRIES = [
    ("United States", "us", "США"),
    ("Canada", "ca", "Канада"),
    ("United Kingdom", "gb", "Великобритания"),
    ("Germany", "de", "Германия"),
    ("France", "fr", "Франция"),
    ("Japan", "jp", "Япония"),
    ("Australia", "au", "Австралия"),
    ("Brazil", "br", "Бразилия"),
    ("India", "in", "Индия"),
    ("China", "cn", "Китай"),
]
