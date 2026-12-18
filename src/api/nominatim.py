"""Модуль для получения географических данных стран через Nominatim API."""

import time

import requests

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"

COUNTRIES = [
    "United States",
    "Canada",
    "Germany",
    "France",
    "United Kingdom",
    "Italy",
    "Spain",
    "Japan",
    "Australia",
    "Netherlands",
]


def get_country_coordinates(country_name: str) -> dict:
    """Получает координаты и границы указанной страны."""
    headers = {"User-Agent": "AircraftMonitoring/1.0 (educational project)"}

    params: dict[str, str | int] = {
        "country": country_name,
        "format": "jsonv2",
        "limit": 1,
        "addressdetails": 1,
    }

    response = requests.get(
        NOMINATIM_URL,
        params=params,
        headers=headers,
        timeout=30,
    )
    response.raise_for_status()

    results = response.json()

    if not results:
        raise ValueError(f"Страна не найдена: {country_name}")

    result = results[0]
    bounds = result["boundingbox"]

    return {
        "name": country_name,
        "country_code": result.get("address", {}).get("country_code"),
        "latitude": float(result["lat"]),
        "longitude": float(result["lon"]),
        "min_lat": float(bounds[0]),
        "max_lat": float(bounds[1]),
        "min_lon": float(bounds[2]),
        "max_lon": float(bounds[3]),
    }


def get_all_countries() -> list[dict]:
    """Получает географические данные всех выбранных стран."""
    countries = []

    for index, country_name in enumerate(COUNTRIES):
        if index > 0:
            time.sleep(1.1)

        country = get_country_coordinates(country_name)
        countries.append(country)

        print(f"Получены координаты: {country_name}")

    return countries
