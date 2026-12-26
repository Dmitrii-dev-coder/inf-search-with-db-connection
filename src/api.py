"""
Модуль для работы с внешними API.

Содержит функции для получения данных о странах через Nominatim API
и данных о самолётах через OpenSky API.
"""

from typing import Any

import requests

from src.config import API_CONFIG, COUNTRIES


def get_country_bounding_boxes() -> list[dict[str, Any]]:
    """
    Получить границы (bounding box) для каждой выбранной страны.

    Использует Nominatim API для получения географических координат
    стран и их границ.

    Returns:
        list: Список словарей с данными о странах:
            - name (str): название страны на английском
            - country_code (str): код страны
            - name_ru (str): название страны на русском
            - min_lat (float): минимальная широта
            - min_lon (float): минимальная долгота
            - max_lat (float): максимальная широта
            - max_lon (float): максимальная долгота

    Raises:
        requests.exceptions.RequestException: при ошибке сетевого запроса
    """
    countries_data = []

    for country_name, country_code, country_name_ru, opensky_name in COUNTRIES:
        # Запрос к Nominatim API для получения границ страны
        params = {
            "q": country_name,
            "format": "json",
            "polygon_geojson": 0,
            "limit": 1,
        }

        headers = {"User-Agent": "AircraftTracker/1.0 (coursework-project)"}

        try:
            response = requests.get(
                API_CONFIG["nominatim_url"], params=params, headers=headers, timeout=10  # type: ignore
            )
            response.raise_for_status()
            data = response.json()

            if data:
                country_info = data[0]
                bounding_box = country_info.get("boundingbox", [])

                if bounding_box:
                    countries_data.append(
                        {
                            "name": country_name,
                            "country_code": country_code,
                            "name_ru": country_name_ru,
                            "opensky_name": opensky_name,
                            "min_lat": float(bounding_box[0]),
                            "max_lat": float(bounding_box[1]),
                            "min_lon": float(bounding_box[2]),
                            "max_lon": float(bounding_box[3]),
                        }
                    )

        except requests.exceptions.RequestException as error:
            print(f"Ошибка при получении данных о стране {country_name}: {error}")

    return countries_data


def get_aeroplanes_for_country(
    min_lat: float, min_lon: float, max_lat: float, max_lon: float, country_name: str
) -> list[dict[str, Any]]:
    """
    Получить список самолётов в воздушном пространстве указанной страны.

    Использует OpenSky API с параметром boundingBox для фильтрации
    самолётов в заданных географических границах.

    Args:
        min_lat (float): минимальная широта
        min_lon (float): минимальная долгота
        max_lat (float): максимальная широта
        max_lon (float): максимальная долгота
        country_name (str): название страны для фильтрации

    Returns:
        list: Список словарей с данными о самолётах. Каждый словарь содержит:
            - icao24 (str): уникальный ICAO-24 адрес
            - callsign (str): позывной
            - country (str): код страны
            - longitude (float): долгота
            - latitude (float): широта
            - velocity (float): скорость
            - altitude (float): высота
            - last_contact (int): время последнего контакта
    """
    # Формируем bounding box для запроса
    bounding_box = f"{min_lon},{min_lat},{max_lon},{max_lat}"

    url = API_CONFIG["opensky_url"]
    params = {"boundingBox": bounding_box}

    aeroplanes = []

    try:
        response = requests.get(url, params=params, timeout=30)  # type: ignore
        response.raise_for_status()
        data = response.json()

        states = data.get("states", [])

        for state in states:
            # state[0] = icao24
            # state[1] = callsign
            # state[2] = country
            # state[5] = longitude
            # state[6] = latitude
            # state[9] = velocity
            # state[10] = altitude
            # state[13] = last_contact
            aeroplanes.append(
                {
                    "icao24": state[0] if len(state) > 0 else "",
                    "callsign": state[1].strip() if len(state) > 1 and state[1] else "",
                    "country": state[2] if len(state) > 2 else "",
                    "longitude": state[5] if len(state) > 5 and state[5] else 0.0,
                    "latitude": state[6] if len(state) > 6 and state[6] else 0.0,
                    "velocity": state[9] if len(state) > 9 and state[9] else 0.0,
                    "altitude": state[10] if len(state) > 10 and state[10] else 0.0,
                    "last_contact": state[13] if len(state) > 13 and state[13] else 0,
                }
            )

    except requests.exceptions.RequestException as error:
        print(f"Ошибка при получении данных о самолётах: {error}")

    # Фильтрация по стране (country из данных OpenSky)
    aeroplanes = [plane for plane in aeroplanes if plane["country"] == country_name]

    return aeroplanes


def get_all_aeroplanes() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """
    Получить данные о странах и самолётах для всех выбранных стран.

    Сначала получает границы стран через Nominatim API,
    затем для каждой страны получает список самолётов через OpenSky API.

    Returns:
        tuple: (countries_data, all_aeroplanes)
            - countries_data (list): список данных о странах
            - all_aeroplanes (list): объединённый список всех самолётов
    """
    print("Получение данных о границах стран...")
    countries_data = get_country_bounding_boxes()
    print(f"Получено данных о {len(countries_data)} странах")

    all_aeroplanes = []

    for country in countries_data:
        print(f"Получение самолётов для {country['name']}...")
        aeroplanes = get_aeroplanes_for_country(
            country["min_lat"],
            country["min_lon"],
            country["max_lat"],
            country["max_lon"],
            country["name"],
        )
        all_aeroplanes.extend(aeroplanes)
        print(f"  Найдено {len(aeroplanes)} самолётов")

    print(f"Всего получено {len(all_aeroplanes)} самолётов")

    # Дедупликация по icao24 (самолёты могут попадать в несколько стран из-за пересечения границ)
    seen = set()
    unique_aeroplanes = []
    for plane in all_aeroplanes:
        if plane["icao24"] not in seen:
            seen.add(plane["icao24"])
            unique_aeroplanes.append(plane)

    print(f"После дедупликации: {len(unique_aeroplanes)} уникальных самолётов")
    return countries_data, unique_aeroplanes
