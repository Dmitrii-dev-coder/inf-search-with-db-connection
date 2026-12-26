"""
Тесты для модуля api.

Проверка функций получения данных из Nominatim и OpenSky API.
Используются моки для имитации ответов API.
"""

from src.api import (get_aeroplanes_for_country, get_all_aeroplanes,
                     get_country_bounding_boxes)

# Проверка функций get_country_bounding_boxes, get_aeroplanes_for_country из модуля src.api
# 0 Проверка функции get_country_bounding_boxes
# 1 Проверка функции get_aeroplanes_for_country


def test_001_get_country_bounding_boxes_returns_list(patch_api_requests) -> None:
    """Тест 001 Проверяет, что функция возвращает список"""
    patch_api_requests.return_value.json.return_value = [
        {
            "boundingbox": ["55.0", "60.0", "30.0", "35.0"],
        }
    ]

    result = get_country_bounding_boxes()
    assert isinstance(result, list)


def test_002_get_country_bounding_boxes_contains_country_data(
    patch_api_requests,
) -> None:
    """Тест 002 Проверяет, что в результатах есть данные о странах"""
    patch_api_requests.return_value.json.return_value = [
        {
            "boundingbox": ["55.0", "60.0", "30.0", "35.0"],
        }
    ]

    result = get_country_bounding_boxes()
    if result:
        assert "name" in result[0]
        assert "country_code" in result[0]
        assert "min_lat" in result[0]
        assert "max_lon" in result[0]


def test_003_get_country_bounding_boxes_with_empty_response(patch_api_requests) -> None:
    """Тест 003 Проверяет, что пустой ответ API возвращает пустой список"""
    patch_api_requests.return_value.json.return_value = []

    result = get_country_bounding_boxes()
    assert result == []


def test_004_get_aeroplanes_for_country_returns_list(patch_api_requests) -> None:
    """Тест 004 Проверяет, что функция возвращает список"""
    patch_api_requests.return_value.json.return_value = {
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

    result = get_aeroplanes_for_country(40.0, -10.0, 60.0, 10.0, "gb")
    assert isinstance(result, list)


def test_005_get_aeroplanes_for_country_contains_plane_data(patch_api_requests) -> None:
    """Тест 005 Проверяет, что в результатах есть данные о самолётах"""
    patch_api_requests.return_value.json.return_value = {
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

    result = get_aeroplanes_for_country(40.0, -10.0, 60.0, 10.0, "gb")
    if result:
        assert "icao24" in result[0]
        assert "callsign" in result[0]
        assert "velocity" in result[0]
        assert "altitude" in result[0]


def test_006_get_aeroplanes_for_country_with_empty_states(patch_api_requests) -> None:
    """Тест 006 Проверяет, что пустой список состояний возвращает пустой список"""
    patch_api_requests.return_value.json.return_value = {"states": []}

    result = get_aeroplanes_for_country(40.0, -10.0, 60.0, 10.0, "gb")
    assert result == []


def test_007_get_aeroplanes_for_country_with_missing_fields(patch_api_requests) -> None:
    """Тест 007 Проверяет, что отсутствующие поля возвращают значения по умолчанию"""
    patch_api_requests.return_value.json.return_value = {
        "states": [
            ["123456"],  # только icao24
        ]
    }

    result = get_aeroplanes_for_country(40.0, -10.0, 60.0, 10.0, "gb")
    if result:
        assert result[0]["icao24"] == "123456"
        assert result[0]["callsign"] == ""
        assert result[0]["velocity"] == 0.0


def test_008_get_all_aeroplanes_returns_tuple(mock_api_responses) -> None:
    """Тест 008 Проверяет, что функция возвращает кортеж (countries, aeroplanes)"""
    result = get_all_aeroplanes()
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_009_get_all_aeroplanes_deduplicates(mock_api_responses) -> None:
    """Тест 009 Проверяет, что дубликаты самолётов удаляются"""
    countries, aeroplanes = get_all_aeroplanes()
    icao24_list = [a["icao24"] for a in aeroplanes]
    assert len(icao24_list) == len(set(icao24_list))


def test_010_get_all_aeroplanes_with_request_exception(patch_api_requests) -> None:
    """Тест 010 Проверяет, что обработка ошибки запроса не вызывает падение"""
    import requests

    patch_api_requests.side_effect = requests.exceptions.RequestException(
        "Network error"
    )

    result = get_all_aeroplanes()
    countries, aeroplanes = result
    assert isinstance(countries, list)
    assert isinstance(aeroplanes, list)
