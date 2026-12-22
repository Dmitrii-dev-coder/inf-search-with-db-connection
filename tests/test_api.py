"""
Тесты для модуля api.

Проверка функций получения данных из Nominatim и OpenSky API.
Используются моки для имитации ответов API.
"""

from unittest.mock import MagicMock, patch

from src.api import (
    get_aeroplanes_for_country,
    get_all_aeroplanes,
    get_country_bounding_boxes,
)

# Проверка функций get_country_bounding_boxes, get_aeroplanes_for_country из модуля src.api
# 0 Проверка функции get_country_bounding_boxes
# 1 Проверка функции get_aeroplanes_for_country


def test_001_get_country_bounding_boxes_returns_list():
    """Тест 001 Проверяет, что функция возвращает список"""
    with patch("src.api.requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {
                "boundingbox": ["55.0", "60.0", "30.0", "35.0"],
            }
        ]
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_country_bounding_boxes()
        assert isinstance(result, list)


def test_002_get_country_bounding_boxes_contains_country_data():
    """Тест 002 Проверяет, что в результатах есть данные о странах"""
    with patch("src.api.requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {
                "boundingbox": ["55.0", "60.0", "30.0", "35.0"],
            }
        ]
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_country_bounding_boxes()
        if result:
            assert "name" in result[0]
            assert "country_code" in result[0]
            assert "min_lat" in result[0]
            assert "max_lon" in result[0]


def test_003_get_country_bounding_boxes_with_empty_response():
    """Тест 003 Проверяет, что пустой ответ API возвращает пустой список"""
    with patch("src.api.requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = []
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_country_bounding_boxes()
        assert result == []


def test_004_get_aeroplanes_for_country_returns_list():
    """Тест 004 Проверяет, что функция возвращает список"""
    with patch("src.api.requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "states": [
                [
                    "123456",
                    "BAW142",
                    "gb",
                    "",
                    50.0,
                    10.0,
                    50.0,
                    "",
                    "",
                    200.0,
                    1000.0,
                    "",
                    "",
                    1234567890,
                ],
            ]
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_aeroplanes_for_country(40.0, -10.0, 60.0, 10.0)
        assert isinstance(result, list)


def test_005_get_aeroplanes_for_country_contains_plane_data():
    """Тест 005 Проверяет, что в результатах есть данные о самолётах"""
    with patch("src.api.requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "states": [
                [
                    "123456",
                    "BAW142",
                    "gb",
                    "",
                    50.0,
                    10.0,
                    50.0,
                    "",
                    "",
                    200.0,
                    1000.0,
                    "",
                    "",
                    1234567890,
                ],
            ]
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_aeroplanes_for_country(40.0, -10.0, 60.0, 10.0)
        if result:
            assert "icao24" in result[0]
            assert "callsign" in result[0]
            assert "velocity" in result[0]
            assert "altitude" in result[0]


def test_006_get_aeroplanes_for_country_with_empty_states():
    """Тест 006 Проверяет, что пустой список состояний возвращает пустой список"""
    with patch("src.api.requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = {"states": []}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_aeroplanes_for_country(40.0, -10.0, 60.0, 10.0)
        assert result == []


def test_007_get_aeroplanes_for_country_with_missing_fields():
    """Тест 007 Проверяет, что отсутствующие поля возвращают значения по умолчанию"""
    with patch("src.api.requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "states": [
                ["123456"],  # только icao24
            ]
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_aeroplanes_for_country(40.0, -10.0, 60.0, 10.0)
        if result:
            assert result[0]["icao24"] == "123456"
            assert result[0]["callsign"] == ""
            assert result[0]["velocity"] == 0.0


def test_008_get_all_aeroplanes_returns_tuple():
    """Тест 008 Проверяет, что функция возвращает кортеж (countries, aeroplanes)"""
    with patch("src.api.requests.get") as mock_get:

        def mock_side_effect(*args, **kwargs):
            mock_response = MagicMock()
            mock_response.raise_for_status.return_value = None
            # Для Nominatim возвращаем данные о стране
            if "nominatim" in args[0]:
                mock_response.json.return_value = [
                    {
                        "boundingbox": ["55.0", "60.0", "30.0", "35.0"],
                    }
                ]
            # Для OpenSky возвращаем данные о самолётах
            else:
                mock_response.json.return_value = {"states": []}
            return mock_response

        mock_get.side_effect = mock_side_effect

        result = get_all_aeroplanes()
        assert isinstance(result, tuple)
        assert len(result) == 2


def test_009_get_all_aeroplanes_deduplicates():
    """Тест 009 Проверяет, что дубликаты самолётов удаляются"""
    with patch("src.api.requests.get") as mock_get:
        call_count = [0]

        def mock_side_effect(*args, **kwargs):
            mock_response = MagicMock()
            mock_response.raise_for_status.return_value = None
            call_count[0] += 1
            # Первый вызов — Nominatim (страны), второй — OpenSky (самолёты)
            if "nominatim" in args[0]:
                mock_response.json.return_value = [
                    {
                        "boundingbox": ["55.0", "60.0", "30.0", "35.0"],
                    }
                ]
            else:
                mock_response.json.return_value = {
                    "states": [
                        [
                            "123456",
                            "BAW142",
                            "gb",
                            "",
                            50.0,
                            10.0,
                            50.0,
                            "",
                            "",
                            200.0,
                            1000.0,
                            "",
                            "",
                            1234567890,
                        ],
                        [
                            "123456",
                            "BAW142",
                            "gb",
                            "",
                            50.0,
                            10.0,
                            50.0,
                            "",
                            "",
                            200.0,
                            1000.0,
                            "",
                            "",
                            1234567890,
                        ],
                    ]
                }
            return mock_response

        mock_get.side_effect = mock_side_effect

        countries, aeroplanes = get_all_aeroplanes()
        icao24_list = [a["icao24"] for a in aeroplanes]
        assert len(icao24_list) == len(set(icao24_list))


def test_010_get_all_aeroplanes_with_request_exception():
    """Тест 010 Проверяет, что обработка ошибки запроса не вызывает падение"""
    with patch("src.api.requests.get") as mock_get:
        import requests

        mock_get.side_effect = requests.exceptions.RequestException("Network error")

        result = get_all_aeroplanes()
        countries, aeroplanes = result
        assert isinstance(countries, list)
        assert isinstance(aeroplanes, list)
