"""
Конфигурация pytest для тестового окружения.

Содержит фикстуры с моками для имитации ответов внешних API,
чтобы избежать дублирования кода в тестах.
"""

from typing import Generator
from unittest.mock import MagicMock, patch

import pytest


@pytest.fixture
def mock_nominatim_response() -> MagicMock:
    """
    Создать имитацию ответа Nominatim API.

    Возвращает объект MagicMock, имитирующий ответ Nominatim
    с данными о географических границах страны.

    Returns:
        MagicMock: имитация ответа с boundingbox.
    """
    mock_response = MagicMock()
    mock_response.json.return_value = [
        {
            "boundingbox": ["55.0", "60.0", "30.0", "35.0"],
        }
    ]
    mock_response.raise_for_status.return_value = None
    return mock_response


@pytest.fixture
def mock_opensky_response() -> MagicMock:
    """
    Создать имитацию ответа OpenSky API с данными о самолётах.

    Возвращает объект MagicMock, имитирующий ответ OpenSky
    с одним тестовым самолётом.

    Returns:
        MagicMock: имитация ответа с states.
    """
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
    return mock_response


@pytest.fixture
def mock_opensky_empty_response() -> MagicMock:
    """
    Создать имитацию пустого ответа OpenSky API.

    Возвращает объект MagicMock, имитирующий пустой ответ OpenSky
    без данных о самолётах.

    Returns:
        MagicMock: имитация пустого ответа с пустым states.
    """
    mock_response = MagicMock()
    mock_response.json.return_value = {"states": []}
    mock_response.raise_for_status.return_value = None
    return mock_response


@pytest.fixture
def mock_api_responses(
    mock_nominatim_response: MagicMock, mock_opensky_response: MagicMock
) -> Generator[MagicMock, None, None]:
    """
    Создать имитацию для всех вызовов API в get_all_aeroplanes().

    Возвращает имитацию, которая возвращает правильный ответ
    для Nominatim и OpenSky вызовов.

    Args:
        mock_nominatim_response: имитация ответа Nominatim.
        mock_opensky_response: имитация ответа OpenSky.

    Returns:
        MagicMock: настроенная имитация requests.get.
    """
    with patch("src.api.requests.get") as mock_get:

        def mock_side_effect(*args, **kwargs):
            if "nominatim" in args[0]:
                return mock_nominatim_response
            return mock_opensky_response

        mock_get.side_effect = mock_side_effect
        yield mock_get


@pytest.fixture
def patch_api_requests() -> Generator[MagicMock, None, None]:
    """
    Создать универсальный патч для requests.get.

    Контекстный менеджер, который патчит requests.get.
    Используется с mock_get.return_value для настройки ответа.

    Yields:
        MagicMock: имитация requests.get.
    """
    with patch("src.api.requests.get") as mock_get:
        yield mock_get
