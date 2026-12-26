"""
Тесты для модуля config.

Проверка конфигурации приложения: чтение .env, значения по умолчанию.
"""

from src.config import API_CONFIG, COUNTRIES, DB_CONFIG

# Проверка функций DB_CONFIG, API_CONFIG, COUNTRIES из модуля src.config
# 0 Проверка функции DB_CONFIG
# 1 Проверка функции API_CONFIG
# 2 Проверка функции COUNTRIES


def test_001_db_config_has_required_keys() -> None:
    """Тест 001 Проверяет, что DB_CONFIG содержит все необходимые ключи"""
    required_keys = ["host", "port", "dbname", "user", "password"]
    for key in required_keys:
        assert key in DB_CONFIG, f"Отсутствует ключ: {key}"


def test_002_db_config_host_is_string() -> None:
    """Тест 002 Проверяет, что host — строка"""
    assert isinstance(DB_CONFIG["host"], str)


def test_003_db_config_port_is_int() -> None:
    """Тест 003 Проверяет, что port — целое число"""
    assert isinstance(DB_CONFIG["port"], int)


def test_004_api_config_has_required_keys() -> None:
    """Тест 004 Проверяет, что API_CONFIG содержит все необходимые ключи"""
    required_keys = ["opensky_url", "nominatim_url"]
    for key in required_keys:
        assert key in API_CONFIG, f"Отсутствует ключ: {key}"


def test_005_api_config_urls_are_strings() -> None:
    """Тест 005 Проверяет, что URL-ы — строки"""
    assert isinstance(API_CONFIG["opensky_url"], str)
    assert isinstance(API_CONFIG["nominatim_url"], str)


def test_006_countries_is_list() -> None:
    """Тест 006 Проверяет, что COUNTRIES — список"""
    assert isinstance(COUNTRIES, list)


def test_007_countries_has_at_least_10_entries() -> None:
    """Тест 007 Проверяет, что выбрано минимум 10 стран"""
    assert len(COUNTRIES) >= 10


def test_008_countries_has_4_elements_per_entry() -> None:
    """Тест 008 Проверяет, что каждая запись содержит 4 элемента"""
    for country in COUNTRIES:
        assert len(country) == 4, f"Некорректная запись: {country}"


def test_009_countries_names_are_strings() -> None:
    """Тест 009 Проверяет, что все элементы записей — строки"""
    for country in COUNTRIES:
        for item in country:
            assert isinstance(item, str), f"Не строка: {item}"


def test_010_countries_codes_are_2_chars() -> None:
    """Тест 010 Проверяет, что коды стран — 2 символа"""
    for country in COUNTRIES:
        assert len(country[1]) == 2, f"Неверный код: {country[1]}"
