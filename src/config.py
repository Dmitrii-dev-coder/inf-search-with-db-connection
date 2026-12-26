"""
Модуль конфигурации приложения.

Содержит параметры подключения к БД, URL-ы API и список выбранных стран.
Параметры читаются из файла .env.
"""

from pathlib import Path

# Функция для чтения переменных из .env файла


def read_env_file(filepath: str | Path) -> dict[str, str]:
    """
    Прочитать файл .env и вернуть словарь с переменными.

    Args:
        filepath (str | Path): путь к файлу .env.

    Returns:
        dict: словарь с парами ключ-значение из .env файла.
    """
    data: dict[str, str] = {}

    if not Path(filepath).exists():
        return data

    with open(filepath, "r", encoding="utf-8-sig") as file:
        for line in file:
            line = line.strip()
            # Пропуск пустых строк и комментариев
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                data[key.strip()] = value.strip()

    return data


# Чтение переменных окружения из .env файла
env_path = Path(__file__).parent.parent / ".env"
env_vars = read_env_file(env_path)


# Параметры подключения к БД PostgreSQL
DB_CONFIG = {
    "host": env_vars.get("DB_HOST", "localhost"),
    "port": int(env_vars.get("DB_PORT", "5432")),
    "dbname": env_vars.get("DB_NAME", "aircraft_db"),
    "user": env_vars.get("DB_USER", "postgres"),
    "password": env_vars.get("DB_PASSWORD", "postgres"),
}

# URL-ы API (читаются из переменных окружения)
API_CONFIG = {
    "opensky_url": env_vars.get(
        "OPENSKY_URL", "https://opensky-network.org/api/states/all"
    ),
    "nominatim_url": env_vars.get(
        "NOMINATIM_URL", "https://nominatim.openstreetmap.org/search"
    ),
}

# Список выбранных стран для отслеживания (не менее 4, минимум 10)
# Формат: (название_на_английском, код_страны, название_на_русском)
COUNTRIES = [
    ("United States", "us", "США", "United States"),
    ("Canada", "ca", "Канада", "Canada"),
    ("United Kingdom", "gb", "Великобритания", "United Kingdom"),
    ("Germany", "de", "Германия", "Germany"),
    ("France", "fr", "Франция", "France"),
    ("Japan", "jp", "Япония", "Japan"),
    ("Australia", "au", "Австралия", "Australia"),
    ("Brazil", "br", "Бразилия", "Brazil"),
    ("India", "in", "Индия", "India"),
    ("China", "cn", "Китай", "China"),
]
